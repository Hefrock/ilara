"""Dashboard (WP5): T5.1 to T5.9 on a fixture dataset, offline."""

from __future__ import annotations

import gzip
import json
import shutil
from datetime import UTC, datetime
from pathlib import Path

import polars as pl
import pytest

from ingest import rawstore
from ingest.capture_log import CaptureLog, CaptureRecord
from ingest.curate import seed
from ingest.parse import runner
from project.dashboard import build

from conftest import REPO

FIXTURE = REPO / "tests/fixtures/doh_dashboard/2026-10-05_responses.json.gz"
SCHOOL = REPO / "tests/fixtures/doh_school_imm"
NOW = datetime(2026, 10, 7, 15, tzinfo=UTC)
CHROMIUM = Path("/opt/pw-browsers/chromium-1194/chrome-linux/chrome")


@pytest.fixture
def site_root(root: Path) -> Path:
    if not (REPO / "data/reference/MANIFEST.json").exists():
        pytest.skip("no reference build")
    shutil.copytree(REPO / "data/reference", root / "data/reference")
    for sub in ("data/seed", "data/sensitivity/seed"):
        shutil.copytree(REPO / sub, root / sub, ignore=shutil.ignore_patterns("MANIFEST.json"))
    seed.load(root, datetime(2026, 10, 7, 4, tzinfo=UTC))
    rawstore.save(
        source_id="doh_dashboard",
        url="https://report.test",
        data=gzip.decompress(FIXTURE.read_bytes()),
        ext="json",
        capture_key="responses",
        fetched_at=datetime(2026, 10, 7, 3, 42, tzinfo=UTC),
        root=root,
    )
    for sid, name, ext in (
        ("doh_school_imm_county", "county_2025-2026.xls", "xls"),
        ("doh_school_imm_school", "school_2025-2026.html.gz", "html"),
    ):
        raw = (SCHOOL / name).read_bytes()
        rawstore.save(
            source_id=sid,
            url="https://school.test",
            data=gzip.decompress(raw) if name.endswith(".gz") else raw,
            ext=ext,
            fetched_at=datetime(2026, 10, 7, 11, 16, tzinfo=UTC),
            root=root,
        )
    runner.run(root)
    t = "2026-10-07T03:43:11Z"
    CaptureLog("r1", root).append(
        CaptureRecord(
            capture_id="r1:01:doh_dashboard",
            source_id="doh_dashboard",
            url="u",
            started_utc=t,
            finished_utc=t,
            http_status=200,
            outcome="changed",
            raw_path=None,
            sha256=None,
            content_hash=None,
            bytes=None,
            runner="local",
        )
    )
    return root


def test_numbers_trace_to_rows(site_root: Path) -> None:  # T5.1
    page = build.build_page(site_root, NOW)
    tiles = {t["key"]: t for t in page.data["tiles"]}
    assert tiles["cum_cases"]["value"] == 1004 and tiles["deaths"]["value"] == 5
    for t in page.data["tiles"]:
        assert t["as_of_date"] and t["source_tier"] == "T1" and t["raw_sha256"]
        assert f">{t['value']:,}<" in page.html  # the number on the page is the row's number
    for r in page.data["statewide"]:
        assert r["as_of_date"] and r["source_tier"]
    for r in page.data["county"]:
        assert r["cum_cases"] is None or (r["as_of_date"] and r["source_tier"])
    embedded = page.html.split('id="dashboard-data">')[1].split("</script>")[0]
    assert json.loads(embedded)["tiles"]


def test_builds_offline_and_writes_files(site_root: Path, tmp_path: Path) -> None:  # T5.2
    out = build.write_site(tmp_path / "site", site_root, NOW)
    assert out.exists() and (tmp_path / "site/plotly.min.js").exists()
    assert "https://cdn" not in out.read_text()  # no network assets referenced


def test_all_counties_and_no_data_distinct(site_root: Path) -> None:  # T5.3
    page = build.build_page(site_root, NOW)
    assert len(page.data["county"]) == 67
    assert build.ramp_color(None, 10) == build.NO_DATA
    assert build.ramp_color(0, 10) == build.BLUE_SEQ[0] != build.NO_DATA
    geo = json.loads((site_root / "data/reference/county_simplified.geojson").read_text())
    fig = build.county_figure(build.county_latest(site_root), geo)
    assert len(fig.data) == 67 + 1  # every county shape plus the colorbar


def test_stale_banner(site_root: Path) -> None:  # T5.4
    assert "Data may be stale" not in build.build_page(site_root, NOW).html
    later = datetime(2026, 10, 12, tzinfo=UTC)
    assert "Data may be stale" in build.build_page(site_root, later).html


def test_banners_explain_a_dead_source_and_missing_updates(site_root: Path) -> None:  # T5.4
    t = "2026-10-08T19:00:00Z"
    CaptureLog("r2", site_root).append(
        CaptureRecord(
            capture_id="r2:01:doh_dashboard",
            source_id="doh_dashboard",
            url="u",
            started_utc=t,
            finished_utc=t,
            http_status=200,
            outcome="failed",
            raw_path=None,
            sha256=None,
            content_hash=None,
            bytes=None,
            runner="local",
            error="report unavailable: data API HTTP 401 KeyFoundInDeletedResource",
        )
    )
    now = datetime(2026, 10, 9, 12, tzinfo=UTC)  # before Friday's capture window
    st = build.status(site_root, now)
    assert st["source_problem"]["reason"] == "the dashboard link no longer opens the report"
    # Figures as of Oct 5; the last good capture (Oct 7 03:43 UTC) came before Wednesday's
    # window opened, so Wednesday could not be checked; nothing is said about DOH publishing.
    assert (st["not_published"], st["not_checked"]) == ([], ["Wed Oct 7"])
    text = " ".join(build.banners(st))
    assert "could not be captured" in text and "Last good capture Tue Oct 6" in text  # 03:43 UTC
    assert "Updates due Wed Oct 7 could not be checked, because the dashboard" in text
    assert "could not be checked" in build.build_page(site_root, now).html


def test_banner_says_doh_had_not_published_when_a_good_capture_saw_old_figures(
    site_root: Path,
) -> None:
    t = "2026-10-07T19:00:00Z"  # good capture in Wednesday's window, figures still as of Oct 5
    CaptureLog("r3", site_root).append(
        CaptureRecord(
            capture_id="r3:01:doh_dashboard",
            source_id="doh_dashboard",
            url="u",
            started_utc=t,
            finished_utc=t,
            http_status=200,
            outcome="unchanged",
            raw_path=None,
            sha256=None,
            content_hash=None,
            bytes=None,
            runner="local",
        )
    )
    st = build.status(site_root, datetime(2026, 10, 8, 12, tzinfo=UTC))
    assert st["source_problem"] is None
    assert (st["not_published"], st["not_checked"]) == (["Wed Oct 7"], [])
    assert "DOH had not published newer figures" in " ".join(build.banners(st))


def test_no_banner_when_current(site_root: Path) -> None:
    st = build.status(site_root, NOW)
    assert st["source_problem"] is None and build.banners(st) == []


def test_no_gated_panels(site_root: Path) -> None:  # T5.5
    for public in (False, True):
        page = build.build_page(site_root, NOW, public=public)
        assert page.data["gated_panels"] == []
        assert "forecast" not in page.html.lower().replace("forecasts are withheld", "")
        assert "watchlist" not in page.html.lower()


def test_csv_exports_match_plotted(site_root: Path, tmp_path: Path) -> None:  # T5.8
    build.write_site(tmp_path / "site", site_root, NOW)
    page = build.build_page(site_root, NOW)
    csv = pl.read_csv(tmp_path / "site/data/statewide.csv")
    assert csv["cum_cases"].to_list() == [r["cum_cases"] for r in page.data["statewide"]]
    cty = pl.read_csv(tmp_path / "site/data/county.csv", schema_overrides={"county_fips": pl.Utf8})
    assert cty["cum_cases"].sum() == 1004


def test_no_t3_derived(site_root: Path) -> None:  # T5.9
    page = build.build_page(site_root, NOW)
    assert "T3-derived" not in page.html
    tiers = {r["source_tier"] for r in page.data["statewide"]}
    assert tiers <= {"T1"}


def test_renders_without_errors_or_horizontal_scroll(
    site_root: Path, tmp_path: Path
) -> None:  # T5.6
    if not CHROMIUM.exists():
        pytest.skip("no local Chromium")
    from playwright.sync_api import sync_playwright

    out = build.write_site(tmp_path / "site", site_root, NOW)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=str(CHROMIUM))
        for vp in ({"width": 1280, "height": 900}, {"width": 390, "height": 844}):
            errors: list[str] = []
            pg = b.new_page(viewport=vp)
            pg.on("console", lambda m, e=errors: e.append(m.text) if m.type == "error" else None)
            pg.goto(out.as_uri())
            pg.wait_for_timeout(1500)
            assert pg.evaluate("document.documentElement.scrollWidth") <= vp["width"]
            assert errors == []
            if vp["width"] == 1280:  # executive band visible without scrolling on desktop
                assert (
                    pg.evaluate("document.querySelector('.tiles').getBoundingClientRect().bottom")
                    < 900
                )
        b.close()


def test_coverage_map_and_strips(site_root: Path, tmp_path: Path) -> None:  # D3
    page = build.build_page(site_root, NOW)
    cov = {r["county_fips"]: r for r in page.data["coverage"]}
    assert len(cov) == 67 and all(r["mmr_pct"] is not None for r in cov.values())
    lan = cov["42071"]
    assert abs(lan["mmr_pct"] - 87.6) <= 0.5 and lan["gap_pts"] == round(95 - lan["mmr_pct"], 1)
    for r in cov.values():
        assert r["source_tier"] == "T1" and r["raw_sha256"]
        assert 0 <= r["gap_pts"] <= 95 and (r["gap_pts"] == 0) == (r["mmr_pct"] >= 95)
    schools = page.data["coverage_schools"]
    shown = [r for r in schools if not r["suppressed_flag"]]
    nd = [r for r in schools if r["suppressed_flag"]]
    assert nd and all(r["mmr_pct"] is None for r in nd)  # ND schools are never given a value
    assert sum(r["schools_suppressed"] or 0 for r in cov.values()) == len(nd)
    assert sum(r["schools_reporting"] or 0 for r in cov.values()) == len(shown)
    # Strip plot: one trace per county, only the default visible, suppressed schools absent.
    geo = json.loads((site_root / "data/reference/county_simplified.geojson").read_text())
    cov_df = build.coverage_county(site_root, build.coverage_schools(site_root))
    fig = build.strip_figure(build.coverage_schools(site_root), cov_df, "42071")
    assert len(fig.data) == 67 and [t.visible for t in fig.data].count(True) == 1
    assert sum(len(t.x) for t in fig.data) == len(shown)
    assert fig.data[page.data["strip_order"].index("42071")].visible is True
    assert len(build.coverage_figure(cov_df, geo).data) == 67 + 1
    for note in ("December", "fewer than 20 students", "Amish and Mennonite"):
        assert note in page.html
    build.write_site(tmp_path / "site", site_root, NOW)
    csv = pl.read_csv(
        tmp_path / "site/data/coverage.csv", schema_overrides={"county_fips": pl.Utf8}
    )
    assert csv["mmr_pct"].to_list() == [cov[f]["mmr_pct"] for f in csv["county_fips"]]
    assert pl.read_csv(tmp_path / "site/data/schools.csv").height == len(schools)
    assert build.build_page(site_root, NOW).html == page.html  # deterministic jitter


def test_strip_follows_map_click(site_root: Path, tmp_path: Path) -> None:  # D3 interaction
    if not CHROMIUM.exists():
        pytest.skip("no local Chromium")
    from playwright.sync_api import sync_playwright

    out = build.write_site(tmp_path / "site", site_root, NOW)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=str(CHROMIUM))
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(out.as_uri())
        pg.wait_for_timeout(1500)
        visible = "document.getElementById('chart-strip').data.findIndex(t => t.visible === true)"
        order = pg.evaluate(
            "JSON.parse(document.getElementById('dashboard-data').textContent).strip_order"
        )
        assert order[pg.evaluate(visible)] == "42071"
        pg.select_option("#strip-county", "42109")  # Snyder
        assert order[pg.evaluate(visible)] == "42109"
        assert "Snyder" in pg.inner_text("#strip-note")
        b.close()


def test_trust_section(site_root: Path, tmp_path: Path) -> None:  # D5
    from ingest.curate.schema import FLAG_CODES

    assert set(FLAG_CODES) <= set(build.FLAG_TEXT)  # every flag code has a plain meaning
    page = build.build_page(site_root, NOW)
    for g in page.data["flags"]:
        assert g["meaning"] in html_unescape(page.html) and g["count"] == len(g["details"])
    assert page.data["reconciliation"] == []  # fixture: no date has two reports yet
    _add_release_rows(site_root)
    page = build.build_page(site_root, NOW)
    recon = {r["as_of_date"]: r for r in page.data["reconciliation"]}
    assert recon["2026-10-05"]["values"] == "1004; 1004" and recon["2026-10-05"]["agree"]
    assert recon["2026-09-11"]["spread"] == 1 and not recon["2026-09-11"]["agree"]
    assert "seed transcription" in recon["2026-09-11"]["reports"]
    for r in page.data["reconciliation"]:
        values = [int(v) for v in r["values"].split("; ")]
        assert len(values) >= 2 and len(values) == len(r["reports"].split("; "))
        assert r["spread"] == max(values) - min(values) and r["agree"] == (r["spread"] == 0)
    assert [d["status"] for d in page.data["capture_days"]] == ["pending"]  # Oct 7, 15:00 UTC
    later = build.build_page(site_root, datetime(2026, 10, 10, tzinfo=UTC))
    assert [d["status"] for d in later.data["capture_days"]] == ["missed", "missed"]
    assert "2 missed (data shown on those days cannot be recovered)" in later.html
    assert "Code commit" in page.html and page.data["build_info"]["git_sha"]
    build.write_site(tmp_path / "site", site_root, NOW)
    for name in ("capture_days", "reconciliation"):
        assert (tmp_path / "site/data" / f"{name}.csv").exists()


def html_unescape(s: str) -> str:
    import html

    return html.unescape(s)


def _add_release_rows(root: Path) -> None:
    """Test-only rows in the temporary store: one agreeing with the dashboard (Oct 5) and one
    differing by one case from the statewide seed (Sep 11)."""
    from datetime import date

    from ingest.curate import store

    fetched = datetime(2026, 10, 7, 21, tzinfo=UTC)
    rows = [
        {
            "jurisdiction": "PA",
            "disease": "measles",
            "source_id": "doh_release",
            "source_tier": "T1",
            "source_label": "DOH newsroom release",
            "as_of_date": d,
            "fetched_at_utc": fetched,
            "ingest_run_id": "testrelease1",
            "raw_sha256": "f" * 64,
            "parser_version": "1.0.1",
            "cum_cases": n,
            "count_definition": "calendar_year",
            "date_precision": "exact",
        }
        for d, n in ((date(2026, 10, 5), 1004), (date(2026, 9, 11), 675))
    ]
    store.write("curated", "case_state", pl.DataFrame(rows), "testrelease1", fetched, root)


def test_who_is_affected_suppresses_small_cells(site_root: Path, tmp_path: Path) -> None:  # C
    page = build.build_page(site_root, NOW)
    demo = page.data["demographics"]
    assert demo["as_of_date"] == "2026-10-05" and demo["source_tier"] == "T1" and demo["raw_sha256"]
    ages = {r["age_group"]: r for r in demo["ages"]}
    assert ages["25-49"]["cases"] == 380 and ages["25-49"]["shown"] == "380"
    # 65+ has 1 case in this snapshot: shown as "<5", and no number anywhere on the site.
    assert ages["65+"] == {"age_group": "65+", "cases": None, "suppressed": True, "shown": "<5"}
    months = {r["report_month"]: r for r in demo["months"]}
    assert months["2026-03"]["shown"] == "not reported"  # blank in the report, not zero (I5)
    assert months["2026-01"]["suppressed"] and months["2026-01"]["cases"] is None  # 3 cases
    assert months["2026-10"]["partial"] and not months["2026-09"]["partial"]
    hosp = {r["age_band"]: r for r in demo["hospitalization"]}
    assert hosp["Under 18"]["shown"] == "59 of 319" and hosp["All ages"]["share_pct"] == 19.7
    build.write_site(tmp_path / "site", site_root, NOW)
    csv = pl.read_csv(tmp_path / "site/data/demographics.csv")
    small = csv.filter(pl.col("suppressed"))
    assert small.height >= 2 and small["cases"].null_count() == small.height
    shown_numbers = {r["cases"] for r in csv.to_dicts() if r["cases"] is not None}
    assert not shown_numbers & {1, 2, 3, 4}


def test_hospitalization_by_age_group_from_2026_10_23(site_root: Path) -> None:  # C, ADR 0018
    rawstore.save(
        source_id="doh_dashboard",
        url="https://report.test",
        data=gzip.decompress(
            (REPO / "tests/fixtures/doh_dashboard/2026-10-23_responses.json.gz").read_bytes()
        ),
        ext="json",
        capture_key="responses",
        fetched_at=datetime(2026, 10, 23, 19, 42, tzinfo=UTC),
        root=site_root,
    )
    runner.run(site_root)
    demo = build.demographics(site_root)
    assert demo is not None and str(demo["as_of_date"]) == "2026-10-23"
    hosp = {r["age_band"]: r for r in demo["hospitalization"]}
    assert list(hosp) == ["0-4", "5-9", "10-17", "18-24", "25-49", "50 and over"]
    assert hosp["0-4"]["shown"] == "59 of 167" and hosp["0-4"]["share_pct"] == 35.3


def test_cdc_cross_check(site_root: Path) -> None:  # S6
    from datetime import date

    from ingest.curate import store

    fetched = datetime(2026, 10, 7, 22, tzinfo=UTC)
    store.write(
        "curated",
        "case_state",
        pl.DataFrame(
            [
                {
                    "jurisdiction": "PA",
                    "disease": "measles",
                    "source_id": "cdc_measles_cases_map",
                    "source_tier": "T1",
                    "source_label": "CDC measles cases by jurisdiction",
                    "as_of_date": date(2026, 10, 1),
                    "fetched_at_utc": fetched,
                    "ingest_run_id": "testcdc00001",
                    "raw_sha256": "e" * 64,
                    "parser_version": "1.0.0",
                    "cum_cases": 963,
                    "count_definition": "calendar_year",
                    "date_precision": "exact",
                }
            ]
        ),
        "testcdc00001",
        fetched,
        site_root,
    )
    page = build.build_page(site_root, NOW)
    # Never part of the DOH series or the same-date reconciliation.
    assert all(r["source_id"] != "cdc_measles_cases_map" for r in page.data["statewide"])
    assert all("CDC" not in r["reports"] for r in page.data["reconciliation"])
    [c] = page.data["cdc_comparison"]
    assert c["cdc_cases"] == 963 and c["doh_after"] == 1004 and c["doh_after_date"] == "2026-10-05"
    assert c["doh_before"] is not None and c["doh_before"] <= 963
    assert c["consistent"] is True
    assert "CDC counts 963 Pennsylvania cases as of 2026-10-01" in page.html


def _luminance(hex_colour: str) -> float:
    r, g, b = (int(hex_colour[i : i + 2], 16) / 255 for i in (1, 3, 5))
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in (r, g, b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def test_colour_blind_safe_palettes() -> None:  # T5.7
    # One hue, ordered by lightness alone, so the ramp reads the same without colour vision.
    lum = [_luminance(c) for c in build.BLUE_SEQ]
    assert all(a > b for a, b in zip(lum, lum[1:], strict=False))
    # No data is told apart from zero by more than hue: it is grey and not on the ramp.
    assert build.NO_DATA not in build.BLUE_SEQ
    # Strip plot: below-target schools (accent) differ from the rest (muted) in lightness too,
    # and position on the axis carries the value anyway.
    assert abs(_luminance(build.SERIES_LIGHT) - _luminance(build.MUTED)) > 0.03


def test_charts_have_text_and_keyboard_access(site_root: Path, tmp_path: Path) -> None:  # T5.7
    page = build.build_page(site_root, NOW)
    charts = page.data["charts"]
    assert set(charts) >= {"chart-statewide", "chart-county", "chart-coverage", "chart-strip"}
    for cid, meta in charts.items():
        assert meta["label"] and "arrow keys" in meta["label"]
        assert f'id="{cid}"' in page.html
    assert len(charts["chart-county"]["points"]) == 67
    assert not any("<5" in p[2] for p in charts.get("chart-ages", {}).get("points", []))
    if not CHROMIUM.exists():
        pytest.skip("no local Chromium")
    from playwright.sync_api import sync_playwright

    out = build.write_site(tmp_path / "site", site_root, NOW)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=str(CHROMIUM))
        pg = b.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(out.as_uri())
        pg.wait_for_timeout(1500)
        for cid in charts:
            el = pg.locator(f"#{cid}")
            assert el.get_attribute("tabindex") == "0" and el.get_attribute("aria-label")
        # Keyboard reaches a county tooltip and the live region reads it.
        pg.focus("#chart-county")
        pg.keyboard.press("ArrowRight")
        pg.wait_for_timeout(200)
        live = pg.inner_text("#chart-live")
        assert live.startswith("Adams") and "(1 of 67)" in live
        hover = "document.querySelector('#chart-county .hoverlayer').textContent"
        assert "Adams" in pg.evaluate(hover)  # the visible tooltip, as with a mouse
        pg.keyboard.press("End")
        assert "(67 of 67)" in pg.inner_text("#chart-live")
        # Enter on a coverage-map county shows its schools, as a click does.
        pg.focus("#chart-coverage")
        for _ in range(3):
            pg.keyboard.press("ArrowRight")
        pg.keyboard.press("Enter")
        pg.wait_for_timeout(200)
        assert pg.input_value("#strip-county") == "42005"  # third county: Armstrong
        # The strip plot reads the schools of the county shown, lowest coverage first.
        pg.focus("#chart-strip")
        pg.keyboard.press("ArrowRight")
        assert "% kindergarten MMR" in pg.inner_text("#chart-live")
        b.close()


def test_onset_weeks_stay_off_the_dashboard_and_out_of_the_model() -> None:  # ADR 0014, 0015
    # Condition 3 of B18: the onset-week series is stored but not shown or modelled until
    # reviewed. The dashboard picks dimensions by name; the model never reads demographics.
    shown = build.demographics(REPO)
    assert shown is not None and "onset" not in json.dumps(shown, default=str)
    model = REPO / "project" / "model"
    for f in model.glob("*.py"):
        text = f.read_text()
        assert "onset_week" not in text and "case_demographics" not in text, f.name


def test_snapshot_without_some_charts_still_builds(
    site_root: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:  # C: the republished report has no report-month chart (2026-11-02 release failure)
    demo = build.demographics(site_root)
    assert demo is not None
    for part in ("months", "ages", "hospitalization"):
        cut = {**demo, part: []}
        monkeypatch.setattr(build, "demographics", lambda _root, cut=cut: cut)
        page = build.build_page(site_root, NOW)
        assert f"snapshot of {demo['as_of_date']} does not give" in page.html
        assert list(page.csv["demographics"].columns) == [
            "dimension",
            "category",
            "cases",
            "suppressed",
        ]
        assert ("chart-months" in page.data["charts"]) == (part != "months")
        assert ("chart-ages" in page.data["charts"]) == (part != "ages")
    monkeypatch.setattr(build, "demographics", lambda _root: {**demo, "months": [], "ages": []})
    build.write_site(tmp_path / "site", site_root, NOW)
    assert pl.read_csv(tmp_path / "site/data/demographics.csv").height == 0


def test_summary_json_for_readme_badge(site_root: Path, tmp_path: Path) -> None:
    import json

    build.write_site(tmp_path / "site", site_root, NOW, public=True)
    summary = json.loads((tmp_path / "site" / "data" / "summary.json").read_text())
    tiles = (tmp_path / "site" / "data" / "tiles.csv").read_text().splitlines()
    cum = next(line for line in tiles if ",cum_cases," in line)
    # The badge repeats the dashboard's own headline figure, with its provenance.
    assert str(summary["confirmed_cases"]) == cum.rsplit(",", 1)[1]
    assert summary["raw_sha256"] in cum and summary["as_of_date"] in cum
    assert summary["badge"].startswith(f"{summary['confirmed_cases']:,} confirmed")
    assert build.headline_summary(None) is None

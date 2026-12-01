"""The only data access module for ``project/`` (I8). DuckDB over Parquet (E01, 4.5).

- ``current(table)``: per natural key, the row with the greatest ``fetched_at_utc``, then
  the highest ``parser_version`` (E20), then the highest ``raw_sha256`` so that ties between
  documents are broken the same way every time. The quality engine flags such ties when the
  documents disagree (``SOURCE_CONFLICT``). A seed row loaded with an unknown count definition
  and later restated with one gives way to the restatement (``_restated``, U17).
- ``as_known_at(table, T)``: ``current`` over rows with ``fetched_at_utc <= T`` only. The only
  source for validation replay (E11).
- ``capture_status()``: latest capture per source (outcome, whether it was good and if not
  why, error) and
  the time of the last good one.
- ``county_scope(scope)``: an event's ``county_scope`` resolved through the crosswalk.
"""

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

import duckdb
import polars as pl

from ingest import capture_log, paths, schedule
from ingest.curate.schema import NATURAL_KEYS, conform
from ingest.curate.schema import SCHOOL_CALENDAR_TITLES as SCHOOL_CALENDAR_TITLES  # for project/
from ingest.curate.store import store_dir
from ingest.reference import crosswalk


def _files(table: str, store: str, root: Path | None) -> list[str]:
    base = store_dir(store, root)
    sub = base / "quarantine" if table == "quarantine" else base / table
    return sorted(str(p) for p in sub.rglob("*.parquet")) if sub.exists() else []


def all_rows(table: str, store: str = "curated", root: Path | None = None) -> pl.DataFrame:
    files = _files(table, store, root)
    if not files:
        return conform(table, pl.DataFrame())
    con = duckdb.connect()
    df = con.execute("SELECT * FROM read_parquet(?, union_by_name = true)", [files]).pl()
    return conform(table, df)


def _latest(df: pl.DataFrame, table: str) -> pl.DataFrame:
    keys = list(NATURAL_KEYS[table])
    if df.height == 0:
        return df
    con = duckdb.connect()
    con.register("t", df.to_arrow())
    order = (
        "fetched_at_utc DESC, "
        "list_transform(string_split(coalesce(parser_version, '0'), '.'), "
        "x -> TRY_CAST(x AS INTEGER)) DESC"
    )
    if "raw_sha256" in df.columns:  # deterministic when two documents share a key (rebuild)
        order += ", raw_sha256 DESC"
    part = ", ".join(f'"{k}"' for k in keys)
    sql = (
        f"SELECT * FROM t QUALIFY row_number() OVER (PARTITION BY {part} ORDER BY {order}) = 1 "
        f"ORDER BY {part}"
    )
    return _restated(conform(table, con.execute(sql).pl()))


def _restated(df: pl.DataFrame) -> pl.DataFrame:
    """A seed row first loaded with ``count_definition`` "unknown" and later restated with a
    definition, from a captured document that states it, is the same figure: the restated row
    replaces it in the current view (the original stays in the store, I2). Matched on source
    and ``seed_row``; only a later restatement counts."""
    need = {"count_definition", "seed_row", "source_id", "fetched_at_utc"}
    if df.height == 0 or not need <= set(df.columns):
        return df
    known = (
        df.filter((pl.col("count_definition") != "unknown") & pl.col("seed_row").is_not_null())
        .group_by("source_id", "seed_row")
        .agg(pl.col("fetched_at_utc").min().alias("_restated_at"))
    )
    if known.height == 0:
        return df
    out = df.join(known, on=["source_id", "seed_row"], how="left")
    drop = (pl.col("count_definition") == "unknown") & (
        pl.col("_restated_at") > pl.col("fetched_at_utc")
    )
    return out.filter(~drop.fill_null(False)).drop("_restated_at")


def current(table: str, store: str = "curated", root: Path | None = None) -> pl.DataFrame:
    return _latest(all_rows(table, store, root), table)


def as_known_at(
    table: str, t: datetime, store: str = "curated", root: Path | None = None
) -> pl.DataFrame:
    if t.tzinfo is None:
        raise ValueError("as_known_at needs a timezone-aware datetime")
    df = all_rows(table, store, root).filter(pl.col("fetched_at_utc") <= t)
    return _latest(df, table)


def capture_status(root: Path | None = None) -> pl.DataFrame:
    recs = capture_log.read_all(root or paths.repo_root())
    if not recs:
        return pl.DataFrame(
            schema={
                "source_id": pl.Utf8,
                "finished_utc": pl.Utf8,
                "outcome": pl.Utf8,
                "good": pl.Boolean,
                "problem": pl.Utf8,
                "error": pl.Utf8,
                "last_good_utc": pl.Utf8,
            }
        )
    df = pl.DataFrame(
        [
            {
                "source_id": r["source_id"],
                "finished_utc": r["finished_utc"],
                "outcome": r["outcome"],
                "good": capture_log.is_good(r),
                "problem": capture_log.problem(r),
                "error": r.get("error"),
            }
            for r in recs
        ],
        schema={
            "source_id": pl.Utf8,
            "finished_utc": pl.Utf8,
            "outcome": pl.Utf8,
            "good": pl.Boolean,
            "problem": pl.Utf8,
            "error": pl.Utf8,
        },
    )
    good = (
        df.filter(pl.col("good"))
        .group_by("source_id")
        .agg(pl.col("finished_utc").max().alias("last_good_utc"))
    )
    latest = df.sort("finished_utc").group_by("source_id").last()
    return latest.join(good, on="source_id", how="left").sort("source_id")


def capture_days(now: datetime, root: Path | None = None) -> pl.DataFrame:
    """Every scheduled dashboard capture day (HANDOFF 8.1) from the first scheduled window to
    ``now``. ``status`` is ``covered`` (a good dashboard capture, ``capture_log.is_good``,
    finished in ``schedule.cover_window``: 18:00 UTC to 06:00 UTC the next day, or to midnight
    before 2026-11-02), ``missed``, or ``pending`` while that window is still open.
    ``catch_up`` counts good captures after it, before 18:00 UTC the next day; they do not
    cover the day (the data shown that afternoon may be lost) but are listed.
    ``by`` lists what started the covering captures (``schedule``, ``workflow_dispatch``, or
    ``unknown`` for records written before triggers were logged); ``unattended`` is true when
    a scheduled run covered the day (G2)."""
    recs = [
        r
        for r in capture_log.read_all(root or paths.repo_root())
        if r["source_id"] == "doh_dashboard" and capture_log.is_good(r)
    ]
    done = [
        (datetime.fromisoformat(r["finished_utc"].replace("Z", "+00:00")), r.get("trigger"))
        for r in recs
    ]
    rows = []
    day = schedule.SCHEDULE_START
    while day <= now.astimezone(UTC).date():
        if day.weekday() in schedule.CAPTURE_DAYS:
            start, end = schedule.cover_window(day)
            catch_end = start + timedelta(days=1)
            within = [trig or "unknown" for t, trig in done if start <= t < end]
            n = len(within)
            status = "covered" if n else ("pending" if now < end else "missed")
            rows.append(
                {
                    "day": day,
                    "status": status,
                    "captures": n,
                    "catch_up": sum(end <= t < catch_end for t, _ in done),
                    "by": ", ".join(sorted(set(within))),
                    "unattended": "schedule" in within,
                }
            )
        day += timedelta(days=1)
    return pl.DataFrame(
        rows,
        schema={
            "day": pl.Date,
            "status": pl.Utf8,
            "captures": pl.Int64,
            "catch_up": pl.Int64,
            "by": pl.Utf8,
            "unattended": pl.Boolean,
        },
    )


G2_WEEKS = 2


def g2_status(now: datetime, root: Path | None = None) -> dict[str, Any]:
    """Gate G2 (HANDOFF 6): two consecutive full Monday, Wednesday, Friday cycles in which every
    capture day was covered by a scheduled run, with no manual or backup dispatch needed. A
    week counts once all its capture days have passed; the first, partial week never does."""
    days = capture_days(now, root)
    weeks: list[dict[str, Any]] = []
    for r in days.to_dicts():
        monday = r["day"] - timedelta(days=r["day"].weekday())
        if not weeks or weeks[-1]["week_of"] != monday:
            weeks.append({"week_of": monday, "days": []})
        weeks[-1]["days"].append(r)
    for w in weeks:
        full = len(w["days"]) == len(schedule.CAPTURE_DAYS)
        w["complete"] = full and all(d["status"] != "pending" for d in w["days"])
        w["unattended"] = w["complete"] and all(d["unattended"] for d in w["days"])
    streak = 0
    for w in reversed([w for w in weeks if w["complete"]]):
        if not w["unattended"]:
            break
        streak += 1
    return {
        "status": "pass" if streak >= G2_WEEKS else "not yet",
        "streak": streak,
        "needed": G2_WEEKS,
        "weeks": weeks,
    }


# Sources whose statewide counts are cross-checks of the DOH figures (S6), not part of the DOH
# series: they are compared with it but never joined to it.
CROSSCHECK_SOURCES = frozenset({"cdc_measles_cases_map"})


DASHBOARD = "doh_dashboard"


def _dashboard_snapshots(table: str, t: datetime, root: Path | None) -> pl.DataFrame:
    """T1 calendar-year dashboard rows of ``table`` as known at ``t`` (latest revision then)."""
    df = as_known_at(table, t, root=root)
    if df.height == 0:
        return df
    return df.filter(
        (pl.col("source_id") == DASHBOARD)
        & (pl.col("source_tier") == "T1")
        & (pl.col("count_definition") == "calendar_year")
        & pl.col("cum_cases").is_not_null()
    )


def published_on_capture_days(
    now: datetime | None = None, root: Path | None = None
) -> dict[str, dict[Any, int]]:
    """The published cumulative counts by day, statewide (``"state"``) and by county FIPS, for
    scoring forecasts (ADR 0028 item 1).

    A day keeps the dashboard snapshot the department dated on it (latest revision), as
    before. A covered Monday, Wednesday or Friday with no snapshot of its own date (the
    department did not update, for example on a holiday) takes the newest snapshot dated before
    it, as known at the end of that day's cover window: the good captures that day are the
    evidence that this was the published total. A day with neither stays a gap (I5).
    """
    now = now or datetime.now(UTC)
    out: dict[str, dict[Any, int]] = {}
    county = _dashboard_snapshots("case_county", now, root)
    county = county.filter(~pl.col("source_id").is_in(list(CROSSCHECK_SOURCES)))
    for fips, d, cum in county.select("county_fips", "as_of_date", "cum_cases").rows():
        out.setdefault(fips, {})[d] = int(cum)
    state = _dashboard_snapshots("case_state", now, root)
    out["state"] = {d: int(c) for d, c in state.select("as_of_date", "cum_cases").rows()}
    for row in capture_days(now, root).to_dicts():
        day = row["day"]
        if row["status"] != "covered" or day in out["state"]:
            continue
        _start, end = schedule.cover_window(day)
        known = min(end, now)
        st = _dashboard_snapshots("case_state", known, root).filter(pl.col("as_of_date") < day)
        if st.height == 0:
            continue
        snap = st["as_of_date"].max()
        totals = set(st.filter(pl.col("as_of_date") == snap)["cum_cases"].to_list())
        if len(totals) != 1:
            continue  # conflicting totals for one snapshot: a gap, never a choice (I5)
        out["state"][day] = int(totals.pop())
        ct = _dashboard_snapshots("case_county", known, root)
        if ct.height:
            for fips, cum in (
                ct.filter(pl.col("as_of_date") == snap).select("county_fips", "cum_cases").rows()
            ):
                out.setdefault(fips, {})[day] = int(cum)
    return out


# ---------------------------------------------------------------- reference data (WP1)

_REF_SCHEMA = {
    "county_fips": pl.Utf8,
    "a_fips": pl.Utf8,
    "b_fips": pl.Utf8,
    "origin": pl.Utf8,
    "dest": pl.Utf8,
}


def reference_table(name: str, root: Path | None = None) -> pl.DataFrame:
    """A reference CSV such as ``geography_county`` or ``population_county``."""
    p = paths.reference_dir(root) / f"{name}.csv"
    if not p.exists():
        raise FileNotFoundError(f"reference table {name} not built (run measles reference build)")
    head = p.read_text().splitlines()[0].split(",")
    return pl.read_csv(p, schema_overrides={k: v for k, v in _REF_SCHEMA.items() if k in head})


def reference_geojson(root: Path | None = None) -> dict:
    """Simplified county boundaries (EPSG:4326) keyed by ``county_fips``."""
    import json

    p = paths.reference_dir(root) / "county_simplified.geojson"
    return json.loads(p.read_text())


def open_flags(root: Path | None = None) -> pl.DataFrame:
    """Open data quality flags of the curated store (latest row per flag)."""
    df = current("data_quality_flag", "curated", root)
    return df.filter(pl.col("status") == "open") if df.height else df


SCOPE_TOKENS = frozenset({"state", "affected_counties"})


def county_scope(scope: str, root: Path | None = None) -> list[str]:
    """FIPS codes (or the tokens ``state`` and ``affected_counties``) for an event's
    ``;``-separated ``county_scope``. Names resolve only through the crosswalk; an unknown name
    raises rather than being guessed."""
    ref = reference_table("county_crosswalk", root)
    xw = dict(ref.select("variant_normalized", "county_fips").rows())
    out = []
    for part in (p.strip() for p in scope.split(";")):
        out.append(part if part in SCOPE_TOKENS else crosswalk.resolve(part, xw))
    return out

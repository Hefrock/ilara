# Ilara: Pennsylvania measles data archive

<p align="center">
  <a href="https://hefrock.github.io/ilara/"><img alt="Live dashboard: confirmed measles cases in Pennsylvania, 2026, with the date of the figure" src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fhefrock.github.io%2Filara%2Fdata%2Fsummary.json&query=%24.badge&label=PA%20measles%202026&color=2563eb&style=for-the-badge&cacheSeconds=3600"></a>
  <a href="https://hefrock.github.io/ilara/"><img alt="Dashboard deployment status" src="https://img.shields.io/github/deployments/Hefrock/ilara/github-pages?label=dashboard&style=for-the-badge"></a>
</p>

<h3 align="center"><a href="https://hefrock.github.io/ilara/">Open the live dashboard →</a></h3>

<p align="center">Reported cases statewide and by county, who is affected, vaccination coverage, and how
each figure was captured. The badge reads the dashboard's own headline figure.</p>

An unofficial, provenance-first archive and county-level model of the 2026 Pennsylvania measles
outbreak.

> **Unofficial independent project.** This is not clinical or public health guidance and is not
> affiliated with or endorsed by any health department or agency. For official information see the
> Pennsylvania Department of Health.

The dashboard is rebuilt after every capture, so it usually reflects each Department of Health
update within an hour or two.

## What it does

The Department of Health updates its measles dashboard on Monday, Wednesday and Friday afternoons
and keeps no history of earlier versions. Ilara captures each update soon after it appears, with a
catch-up capture the next morning, so the record of what was published on each day is not lost. A
daily lighter capture collects the department's measles page, newsroom and health alerts, school
immunization data, CDC case counts, Census reference data and the Lancaster County health
department's page.

Every capture is saved exactly as received, with a SHA-256 hash, before anything else happens to
it. The captures are then parsed into tables where each row records where it came from. Each week
a data release is tagged. The dashboard is rebuilt after every capture.

A county-level transmission model sits on top of the data. It is fitted to the reported county
counts and makes forecasts one to four weeks ahead. Those forecasts are not published: they are
scored each week against what was later reported, and they will be shown only if they beat a
simple baseline (Gate G4).

The project is also meant for teaching: what went wrong while building it, and what each problem
taught, is written up for students of outbreak epidemiology.

## Getting the data

- **Dashboard downloads:** each chart and table on the [dashboard](https://hefrock.github.io/ilara/)
  has a CSV download.
- **Weekly releases:** git tags `data-YYYY-Www` (for example `data-2026-W48`), each with a manifest
  in [`data/releases/`](data/releases/) listing the week's captures, any days not covered and the
  quality flags raised.
- **Current tables:** [`data/exports/`](data/exports/) holds the statewide counts, county counts
  and events as CSV, as of the latest weekly release, with source, dates and hash on every row.
- **Everything:** the raw captures (`data/raw/`), the capture log (`data/capture_log/`) and the
  curated tables (`data/curated/`, Parquet) are all in this repository.

## Status

Capture, curation, weekly releases and the public dashboard run automatically. The model was first
fitted to real data on 28 October 2026. Its forecasts are scored each week against counts frozen
two weeks after each week ends; the decision on publishing them comes after eight weekly
forecasts, no earlier than mid-January 2027. If the model does not beat the baseline, the forecasts
stay unpublished and the project continues as a data archive ([ADR 0030](docs/adr/0030-archive-only-if-g4-fails.md)).

How the data and model work: [`docs/methods.md`](docs/methods.md). Progress:
[`docs/PROGRESS.md`](docs/PROGRESS.md). Build plan: [`docs/HANDOFF.md`](docs/HANDOFF.md).
Decisions: [`docs/adr/`](docs/adr/). Thirteen lessons for students, from what went wrong:
[`docs/lessons.md`](docs/lessons.md).

## Reading the numbers

- **Counts are a floor.** Reported cases are cases known to and published by public health
  authorities, and are revised. Many infections are never reported.
- **Dates are report dates.** The dashboard gives no onset dates, so nothing here says when people
  fell ill. The most recent weeks always look lower than they will end up.
- **Gaps stay gaps.** A figure the department did not publish is shown as missing, never estimated
  or filled in. The archive starts on 5 October 2026: earlier dashboard updates were never saved
  anywhere, so county figures before then exist only as later totals.
- **Small numbers are suppressed.** Counts of 1 to 4 in the "who is affected" breakdowns are shown
  as "<5" and carry no number in the downloads.
- **Forecasts withheld until validated.** Model output is not published until it beats a simple
  persistence baseline on held-out data.
- **Every figure is traceable.** Each row names its source and carries the SHA-256 hash of the raw
  capture it came from, or of the reference file for the few early figures entered from
  department documents by hand.

## Where things are

`ingest/` captures, parses and checks the data. `project/` holds the model, its validation and the
dashboard. `data/` holds the raw captures, the curated tables, the exports, the release manifests
and the quality report. `docs/` holds the methods, sources, decisions and progress log.

## Reproduce

```sh
uv sync --all-extras
make check     # lint, type check, tests, guards (no network)
make verify    # recompute raw hashes and provenance links
make rebuild   # regenerate the curated tables from raw and seed files
make dashboard # build the static site (the published one: uv run measles dashboard build --public)
```

## Licence

Code: MIT (see `LICENSE`). Data: each source's own terms apply; only government-sourced data
(Pennsylvania DOH, CDC, US Census Bureau) appears in the public tables and on the dashboard.
Figures attributed to the dashboard by news reports are kept separately under `data/sensitivity/`
and used only in labelled sensitivity checks.

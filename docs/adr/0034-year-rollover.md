# ADR 0034: the 2027 year rollover of the DOH dashboard

Status: **proposed** (drafted 2027-01-01 at the owner's request; nothing below is implemented
until the owner accepts it).

## Context

The DOH dashboard is the only T1 source with a dated county series. Its headline figures come
in two definitions: "Year to date" (`calendar_year`) and "April - Present" (`since_april`).
Nobody has said what DOH will do at the turn of the year, and nothing in the docs covers it.
On 2026-12-31, a code search found these assumptions that 2026 never ends:

- **Parser** (`ingest/parse/doh_dashboard.py`, 1.8.0). The report's table names are fixed
  constants: `PAmeasles2026_Public`, `PAmeasles2026_map_Public*`, `PAmeasles2026_Public_mmr`,
  `PAmeasles2026_Public_hosp`, `PAmeasles2026_agedist` and `PAmeasles2026_epicurve`.
  `REPORT_YEAR = 2026` dates the dose months and report months. If the tables are renamed,
  no card matches, so the capture yields no rows. The raw capture is still saved (I1).
- **County definition.** The county table has no TimeFrame filter. It is labelled
  `calendar_year` only when its total equals the year-to-date total of the same capture,
  and `unknown` otherwise.
- **`calendar_year` carries no year.** `ingest/access.py`, `project/model/calibrate.py`,
  `project/model/pa.py` and `project/dashboard/build.py` each select
  `count_definition == "calendar_year"` and treat the result as one cumulative series.
  Weekly counts are differences of that series. A reset to the 2027 total would show up as
  a large negative week.
- **Quality checks.**
  - T3.6 flags any fall in a cumulative series (`CUM_DECREASE`).
  - T3.15 (`_county_drop`, ADR 0016) quarantines a whole county load whose sum is lower
    than the last earlier snapshot (`COUNTY_COUNT_DROP`).
  - So a reset county table would be quarantined, not stored.
- **Dashboard.** The headline tile reads "Confirmed cases, 2026". The page title and one
  heading also say 2026.

Observed so far:

- Through 2026, `calendar_year` minus `since_april` was exactly 12 in all 34 dashboard
  snapshots (2026-10-05 to 2026-12-30). So the two series give identical weekly increases.
- `since_april` exists only statewide. No county series is labelled with it.

What this means for Gate G4:

- Under ADR 0028, the eighth origin (2026-12-16) has its last target in the week ending
  2026-12-30. That target freezes on 2027-01-13.
- No target that G4 counts crosses 1 January. G4 itself therefore does not depend on how
  the rollover is handled.
- G4 still needs the 2027-01-06 and 2027-01-13 check-ins to run without error. After G4,
  the targets of s1 (through origin 2027-02-03) cross the new year, and so would any
  version 1 forecasts.

## Decision (proposed)

1. **Do not guess what DOH will do.**
   - No parser or model change is made ahead of the first 2027 capture (I5).
   - Capture continues unchanged. Raw files are saved whatever the parse result (I1).
   - The fix is written against a golden-file test built from the real first 2027 capture,
     per the session protocol.
   - Until then, a parse that fails or yields no rows is reported as an alert, not papered
     over.
2. **`calendar_year` means the calendar year of `as_of_date`.**
   - The E14 enum is unchanged, and no column is added.
   - Every consumer that builds a cumulative `calendar_year` series must keep it to a single
     year (`as_of_date.year`).
   - Rows from different years are never differenced against each other.
3. **Parser 1.9.0.**
   - The report year is read from each capture's own table names (`PAmeasles(\d{4})_...`),
     not from a constant.
   - A year that differs from the calendar year of `as_of_date` is flagged, and that
     capture's rows are not stored.
   - The county table is labelled `calendar_year` if its total equals the year-to-date
     total, `since_april` if it equals the April - Present total, and `unknown` otherwise.
   - Tables and labels DOH has not used before still raise a flag, as they do today.
4. **Quality checks compare like with like.**
   - T3.6 and T3.15 compare only rows with the same `count_definition`.
   - For `calendar_year`, they also compare only rows from the same year.
   - A lower `calendar_year` total in a new year is a new series, not a decrease. It is
     neither flagged nor quarantined.
5. **The model and scoring read a continuous outbreak series where one exists.**
   - If DOH keeps "April - Present" running into 2027, version 1 fits and validation read
     `since_april` in place of `calendar_year`.
   - This changes the data the model reads, not its rules or parameters (ADR 0026).
   - The switch is made only after a check shows that every 2026 target is identical under
     both series, so frozen scores do not move. The check must cover states, groups and
     counties.
   - Counties can switch only if their table is labelled `since_april` under item 3.
6. **No splicing by default.** Suppose DOH offers no continuous series, at some level.
   - Any target whose week crosses 1 January stays unscored and is counted as a gap (I5).
     Later targets, within 2027, are scored as usual.
   - Joining the two years (the 2026 final total minus the start value, plus the 2027
     year-to-date figure) would need a capture dated 2026-12-31 for every geography. It
     would also lose any later revision of 2026.
   - That splice is allowed only if the owner approves it separately.
7. **Dashboard labels follow the data.**
   - The headline year comes from the `as_of_date` of the row shown.
   - The final 2026 totals stay visible as the last 2026 snapshot.
   - The 2026 and 2027 calendar-year series are plotted as separate lines, never joined.

## Consequences

- The first 2027 capture needs a human look before the 2027-01-06 check-in. If that capture
  does not parse, the check-in reports it and does not fit on a partial series.
- G4 can still be decided on 2027-01-13 as planned (ADR 0028, ADR 0030).
- If DOH does not continue "April - Present", county-level scoring of s1 loses its
  cross-year targets. This gap is recorded and not filled.
- Work after acceptance:
  - the parser change and its golden-file test (WP3);
  - year-scoped quality checks and `access` helpers (WP3);
  - series selection in `calibrate.py`, `pa.py` and validation (WP6), behind a test that
    pins the 2026 targets;
  - dashboard labels (WP5).

# ADR 0032: rebuild the public dashboard after every capture

Status: **accepted** (owner, 2026-12-07). Amends ADR 0031 item 3.

## Context

ADR 0031 published the public dashboard from the weekly release workflow, so the site and the
README badge could be up to a week behind the Department of Health, which updates on Monday,
Wednesday and Friday. The dashboard reads the current curated tables, not the release, so
nothing ties it to the weekly cadence.

## Decision

A separate workflow, `pages.yml`, builds the `--public` dashboard and deploys it to Pages each
time `capture-dashboard`, `capture-light`, `reparse` or `release` completes successfully on
main, and on demand. The release workflow no longer deploys. One deploy runs at a time; a run
that waits builds from the newest main. A failed capture deploys nothing.

## Consequences

- The site and badge follow each capture within minutes. Weekly releases, tags and exports are
  unchanged: they remain the citable, versioned record.
- Several Pages builds a day (about 3 minutes each). Actions minutes are free for a public
  repository.
- The public build is the only one deployed, so forecast and watchlist panels stay out until
  G4 (I11), as before.
- Amended 2026-12-08: GitHub's deploy step failed 3 times in the first 9 deploys, unable to
  read the artifact just uploaded, and a whole-job re-run then fails on two artifacts. The deploy
  is now retried once in the same run after a one-minute pause; only a second failure fails the
  run and sends the failure email.

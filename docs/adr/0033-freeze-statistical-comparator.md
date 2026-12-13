# ADR 0033: freeze the statistical comparator s1 from origin 2026-12-16

Status: **accepted** (owner, 2026-12-13: "yes, freeze the statistical comparator from Dec 16").

## Context

[ADR 0029](0029-model-version-2-plan.md) built a simple statistical comparator, `s1`
(`project/model/statistical.py`), to test whether the transmission model adds forecasting value.
It was to be frozen with model version 2, which was paused, so `s1` was never frozen or scored.

A diagnostic run on 2026-12-13 scored `s1` on origins already seen (2026-11-18 to 2026-12-02).
It does not count towards anything, because those origins were seen first
([lesson 12](../lessons.md)). As a pattern only (outputs stay private, I10):

- It is better than version 1 in Lancaster at one week and in the counties with few cases.
- It is worse statewide, where it extrapolates short swings.
- Its 80 percent intervals are too narrow.
- Like version 1, it would fail G4 on those origins.

## Decision

1. **Frozen as it stands.** `s1` is frozen with its rules unchanged: `VERSION = "s1"`,
   `GROWTH_MIN = 0.5`, `GROWTH_MAX = 2.0`, `K_MIN = 1.0`, `K_MAX = 1000.0`, four weeks of
   history. `statistical.FROZEN_FROM = 2026-12-16` records the freeze. A test pins these
   values, so a later change has to be a new comparator version, not an edit.
2. **Scored only on origins from 2026-12-16.** The command is
   `run_validation --model s1 --first 2026-12-16`. The rules for targets, freezing of outcomes
   and groups are the same as for version 1 ([ADR 0028](0028-scoring-rules-proposed.md)).
3. **Reported, not gated.** The weekly check-in reports `s1` beside version 1 and persistence.
   `--write-gate` stays limited to the frozen model version (`pa.MODEL_VERSION`), so
   `data/validation_gate.json` and the publication of forecasts are decided by version 1 alone,
   as [ADR 0030](0030-archive-only-if-g4-fails.md) sets out.
4. **Its own G4-style result.** After eight origins (2026-12-16 to 2027-02-03), with the last
   two-week target frozen around 2027-03-03, the check-in reports the G4 criteria applied to
   `s1`, for the write-up only.
5. **Not affected by version 1's stop rule.** If version 1 fails G4, the weekly fits of
   version 1 stop (ADR 0030), but `s1` scoring needs no fit and costs about half a minute. It
   continues until its eighth origin is scored, then stops.

## Consequences

- The weekly check-in's scheduled prompt gains the `s1` scoring and report step.
- The write-up can say whether even a simple forecast beat persistence on origins it had not
  seen, which makes a negative result for version 1 easier to interpret.

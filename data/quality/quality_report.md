# Data quality report

Generated 2027-01-02T18:57:56Z by `measles quality` (engine 1.0.0). Latest dashboard data as of 2026-12-30 (DOH refreshed the report 2026-12-30T18:43:23Z). Regenerated on every capture run; flags are the durable record (`data_quality_flag`).

Reported counts are a floor. Conflicts below are shown, not resolved (I5). Rows from the sensitivity store (news-derived, secondary) are labelled with their tier and are never used in default views.

## Open flags

- **CUM_DECREASE** (3)
  - curated: curated county calendar_year|42053: 2 on 2026-10-16 (doh_dashboard:9f30e9452b4a (T1)) then 0 on 2026-10-19 (doh_dashboard:70e0a95365a3 (T1))
  - curated: curated county calendar_year|42087: 194 on 2026-10-19 (doh_dashboard:70e0a95365a3 (T1)) then 193 on 2026-10-21 (doh_dashboard:ef551822417a (T1))
  - curated: curated county calendar_year|42001: 3 on 2026-12-18 (doh_dashboard:083866c9ca01 (T1)) then 2 on 2026-12-21 (doh_dashboard:962c0d192907 (T1))
- **DATE_TO_CONFIRM** (4)
  - curated: data/seed/statewide_backfill.csv sw-004: date to confirm
  - curated: data/seed/statewide_backfill.csv sw-005: date to confirm
  - sensitivity: data/sensitivity/seed/statewide_t3_derived.csv sw-m01: date to confirm
  - sensitivity: data/sensitivity/seed/statewide_t3_derived.csv sw-m04: date to confirm
- **DEFINITION_UNKNOWN** (1)
  - curated: county table total 1360 differs from the year-to-date total 1260
- **DEMOGRAPHIC_SUM_MISMATCH** (1)
  - curated: hospitalizations by age group (groups ['0-4', '10-17', '18-24', '25-49', '5-9', '50+'], hospitalized 251 of 1317, totals 238 of 1260) not stored
- **PARSE_SCHEMA_CHANGE** (9)
  - curated: data/raw/doh_dashboard/2026/20261007T022732Z_f326ab94771c.json.gz: DashboardParseError: no data query responses in the capture
  - curated: data/raw/doh_dashboard/2026/20261013T194612Z_368a496a6009.json: DashboardParseError: no data query responses in the capture
  - curated: data/raw/doh_dashboard/2026/20261014T210515Z_431aa79bf630.json: DashboardParseError: no data query responses in the capture
  - curated: cases by age group not found in the capture
  - curated: cases by report month not found in the capture (x5)
- **SOURCE_CONFLICT** (1)
  - curated: curated case_state 2026-08-25|doh_release|calendar_year: cum_cases 393, counties_with_cases 29 (ccf7dcb81392); cum_cases 393, counties_with_cases 28 (ab7b6de37998)

## Capture freshness

- cdc_measles_cases_map: last outcome unchanged, last good 2027-01-01T21:26:22Z (22 h ago)
- cdc_measles_cases_weekly: last outcome unchanged, last good 2027-01-01T21:26:27Z (22 h ago)
- cdc_measles_national: last outcome unchanged, last good 2027-01-01T21:26:07Z (22 h ago)
- cdc_measles_states_config: last outcome unchanged, last good 2027-01-01T21:26:12Z (22 h ago)
- cdc_measles_weekly_config: last outcome unchanged, last good 2027-01-01T21:26:17Z (22 h ago)
- census_cartographic: last outcome unchanged, last good 2027-01-01T21:26:02Z (22 h ago)
- census_commuting: last outcome unchanged, last good 2027-01-01T21:25:56Z (22 h ago)
- census_commuting_index: last outcome changed, last good 2027-01-01T21:26:02Z (22 h ago)
- census_popest_agesex: last outcome unchanged, last good 2027-01-01T21:25:51Z (22 h ago)
- census_popest_totals: last outcome unchanged, last good 2027-01-01T21:25:46Z (22 h ago)
- doh_dashboard: last outcome changed, last good 2027-01-02T18:57:53Z (0 h ago)
- doh_han_index: last outcome unchanged, last good 2027-01-01T21:25:31Z (22 h ago)
- doh_han_pdf: one-time backfill, last good 2026-12-03T16:47:36Z
- doh_measles_page: last outcome unchanged, last good 2027-01-01T21:25:20Z (22 h ago)
- doh_newsroom: last outcome unchanged, last good 2027-01-01T21:25:26Z (22 h ago)
- doh_release: one-time backfill, last good 2026-10-07T20:06:08Z
- doh_school_imm_county: last outcome unchanged, last good 2027-01-01T21:25:36Z (22 h ago)
- doh_school_imm_school: last outcome unchanged, last good 2027-01-01T21:25:40Z (22 h ago)
- local_hd_lancaster: last outcome unchanged, last good 2027-01-01T21:26:33Z (22 h ago)
- wayback_cdx: one-time backfill, last good 2026-12-02T12:37:14Z

## Implied counts

- sensitivity sw-008: 115 new with no start date; no implied count computed (see the weekly comparison below).
- curated doh_release:a5eb00f043e8: implies 424 on 2026-08-26 (460 - 36)
- curated doh_release:234bc9d2bd18: implies 460 on 2026-08-28 (497 - 37)
  - agrees with curated doh_release:a5eb00f043e8 (T1) = 460 on 2026-08-28
- curated doh_release:d397e92aff80: implies 497 on 2026-08-31 (540 - 43)
  - agrees with curated doh_release:234bc9d2bd18 (T1) = 497 on 2026-08-31
  - hint: curated sw-004 (date to confirm) has the same count 497, so it may be as of 2026-08-31
- curated doh_release:6ce22677fdb3: implies 594 on 2026-09-08 (624 - 30)
- curated doh_release:afe524156bc0: implies 624 on 2026-09-09 (676 - 52)
  - agrees with curated doh_release:6ce22677fdb3 (T1) = 624 on 2026-09-09
- curated sw-006: implies 624 on 2026-09-09 (676 - 52)
  - agrees with curated doh_release:6ce22677fdb3 (T1) = 624 on 2026-09-09
- curated doh_release:82bd1a1d894a: implies 676 on 2026-09-11 (693 - 17)
  - agrees with curated doh_release:afe524156bc0 (T1) = 676 on 2026-09-11
  - agrees with curated seed_statewide:sw-006 (T1) = 676 on 2026-09-11
- curated doh_release:ef62d735ed4a: implies 693 on 2026-09-14 (731 - 38)
  - agrees with curated doh_release:82bd1a1d894a (T1) = 693 on 2026-09-14
- curated doh_release:4f1646001515: implies 792 on 2026-09-21 (835 - 43)
  - agrees with sensitivity seed_statewide:sw-007 (T3-derived) = 792 on 2026-09-21
- curated doh_release:2b71da109623: implies 835 on 2026-09-23 (890 - 55)
  - agrees with curated doh_release:4f1646001515 (T1) = 835 on 2026-09-23
- curated doh_release:c8427b621a17: implies 890 on 2026-09-25 (903 - 13)
  - agrees with curated doh_release:2b71da109623 (T1) = 890 on 2026-09-25
- curated doh_release:d79c1b904df0: implies 903 on 2026-09-28 (943 - 40)
  - agrees with curated doh_release:c8427b621a17 (T1) = 903 on 2026-09-28
  - agrees with sensitivity seed_statewide:sw-008 (T3-derived) = 903 on 2026-09-28
- curated sw-009: implies 903 on 2026-09-28 (943 - 40)
  - agrees with curated doh_release:c8427b621a17 (T1) = 903 on 2026-09-28
  - agrees with sensitivity seed_statewide:sw-008 (T3-derived) = 903 on 2026-09-28
- curated doh_release:91b3184e5b08: implies 943 on 2026-09-30 (977 - 34)
  - agrees with curated doh_release:d79c1b904df0 (T1) = 943 on 2026-09-30
  - agrees with curated seed_statewide:sw-009 (T1) = 943 on 2026-09-30
- curated sw-004: implies 460 on 2026-08-28 (497 - 37) (row is quarantined: date to confirm)
  - agrees with curated doh_release:a5eb00f043e8 (T1) = 460 on 2026-08-28
- curated sw-005: implies 497 on 2026-08-31 (540 - 43) (row is quarantined: date to confirm)
  - agrees with curated doh_release:234bc9d2bd18 (T1) = 497 on 2026-08-31
  - hint: curated sw-004 (date to confirm) has the same count 497, so it may be as of 2026-08-31

## Seed conflicts

- sensitivity sw-008: 903 on 2026-09-28 with 115 new in the week implies 788 on 2026-09-21; sensitivity sw-007 (T3-derived) says 792: conflicts

## Source conflicts

- curated case_state 2026-08-25|doh_release|calendar_year: cum_cases 393, counties_with_cases 28 (ab7b6de37998); cum_cases 393, counties_with_cases 29 (ccf7dcb81392)

## Non-monotonic series

- curated county calendar_year|42001: 3 (2026-12-18) -> 2 (2026-12-21)
- curated county calendar_year|42053: 2 (2026-10-16) -> 0 (2026-10-19)
- curated county calendar_year|42087: 194 (2026-10-19) -> 193 (2026-10-21)

## County sums

- curated doh_dashboard 2026-10-05 (calendar_year): 67 county rows sum to 1004; curated doh_dashboard:592880a918d0 (T1) total 1004 (consistent)
- curated doh_dashboard 2026-10-07 (calendar_year): 67 county rows sum to 1078; curated doh_dashboard:1953c5cca960 (T1) total 1078 (consistent)
- curated doh_dashboard 2026-10-09 (calendar_year): 67 county rows sum to 1136; curated doh_dashboard:2337068c2d2e (T1) total 1136 (consistent)
- curated doh_dashboard 2026-10-14 (calendar_year): 67 county rows sum to 1222; curated doh_dashboard:510f30aedf39 (T1) total 1222 (consistent)
- curated doh_dashboard 2026-10-16 (calendar_year): 67 county rows sum to 1260; curated doh_dashboard:e1883c0b3e09 (T1) total 1260 (consistent)
- curated doh_dashboard 2026-10-19 (calendar_year): 67 county rows sum to 1286; curated doh_dashboard:70e0a95365a3 (T1) total 1286 (consistent)
- curated doh_dashboard 2026-10-21 (calendar_year): 67 county rows sum to 1317; curated doh_dashboard:3bb1f62f0df3 (T1) total 1317 (consistent)
- curated doh_dashboard 2026-10-23 (calendar_year): 67 county rows sum to 1338; curated doh_dashboard:5c4c01c919f6 (T1) total 1338 (consistent)
- curated doh_dashboard 2026-10-26 (calendar_year): 67 county rows sum to 1360; curated doh_dashboard:0e20267f4b11 (T1) total 1360 (consistent)
- curated doh_dashboard 2026-10-28 (calendar_year): 67 county rows sum to 1398; curated doh_dashboard:80d76da363f0 (T1) total 1398 (consistent)
- curated doh_dashboard 2026-10-30 (calendar_year): 67 county rows sum to 1426; curated doh_dashboard:18519334e47c (T1) total 1426 (consistent)
- curated doh_dashboard 2026-11-02 (calendar_year): 67 county rows sum to 1433; curated doh_dashboard:34787ed48e0d (T1) total 1433 (consistent)
- curated doh_dashboard 2026-11-04 (calendar_year): 67 county rows sum to 1467; curated doh_dashboard:fd95ada62df6 (T1) total 1467 (consistent)
- curated doh_dashboard 2026-11-06 (calendar_year): 67 county rows sum to 1487; curated doh_dashboard:b227ed2ea022 (T1) total 1487 (consistent)
- curated doh_dashboard 2026-11-09 (calendar_year): 67 county rows sum to 1505; curated doh_dashboard:df12de9b7e4b (T1) total 1505 (consistent)
- curated doh_dashboard 2026-11-13 (calendar_year): 67 county rows sum to 1542; curated doh_dashboard:e883b82dd57a (T1) total 1542 (consistent)
- curated doh_dashboard 2026-11-16 (calendar_year): 67 county rows sum to 1561; curated doh_dashboard:4c637fa822e5 (T1) total 1561 (consistent)
- curated doh_dashboard 2026-11-18 (calendar_year): 67 county rows sum to 1589; curated doh_dashboard:2a09ab3a8527 (T1) total 1589 (consistent)
- curated doh_dashboard 2026-11-20 (calendar_year): 67 county rows sum to 1631; curated doh_dashboard:9e726bf3ef45 (T1) total 1631 (consistent)
- curated doh_dashboard 2026-11-23 (calendar_year): 67 county rows sum to 1638; curated doh_dashboard:4d897015d2a6 (T1) total 1638 (consistent)
- curated doh_dashboard 2026-11-25 (calendar_year): 67 county rows sum to 1679; curated doh_dashboard:c305cf31527a (T1) total 1679 (consistent)
- curated doh_dashboard 2026-11-30 (calendar_year): 67 county rows sum to 1707; curated doh_dashboard:a78d672c0fb7 (T1) total 1707 (consistent)
- curated doh_dashboard 2026-12-02 (calendar_year): 67 county rows sum to 1771; curated doh_dashboard:fbba6873e60b (T1) total 1771 (consistent)
- curated doh_dashboard 2026-12-04 (calendar_year): 67 county rows sum to 1804; curated doh_dashboard:ca542303e065 (T1) total 1804 (consistent)
- curated doh_dashboard 2026-12-07 (calendar_year): 67 county rows sum to 1820; curated doh_dashboard:8801ed46cb24 (T1) total 1820 (consistent)
- curated doh_dashboard 2026-12-09 (calendar_year): 67 county rows sum to 1864; curated doh_dashboard:c2de12d0a3bb (T1) total 1864 (consistent)
- curated doh_dashboard 2026-12-11 (calendar_year): 67 county rows sum to 1906; curated doh_dashboard:1ed3d232d3eb (T1) total 1906 (consistent)
- curated doh_dashboard 2026-12-14 (calendar_year): 67 county rows sum to 1930; curated doh_dashboard:283281963dea (T1) total 1930 (consistent)
- curated doh_dashboard 2026-12-16 (calendar_year): 67 county rows sum to 1961; curated doh_dashboard:a437c4ffcdbe (T1) total 1961 (consistent)
- curated doh_dashboard 2026-12-18 (calendar_year): 67 county rows sum to 1978; curated doh_dashboard:083866c9ca01 (T1) total 1978 (consistent)
- curated doh_dashboard 2026-12-21 (calendar_year): 67 county rows sum to 1984; curated doh_dashboard:4e4b5b259f67 (T1) total 1984 (consistent)
- curated doh_dashboard 2026-12-23 (calendar_year): 67 county rows sum to 2018; curated doh_dashboard:76034047c9d4 (T1) total 2018 (consistent)
- curated doh_dashboard 2026-12-28 (calendar_year): 67 county rows sum to 2040; curated doh_dashboard:beaaabed3911 (T1) total 2040 (consistent)
- curated doh_dashboard 2026-12-30 (calendar_year): 67 county rows sum to 2068; curated doh_dashboard:51eed8cf3094 (T1) total 2068 (consistent)
- sensitivity seed_t3_county 2026-08-25 (unknown): 2 county rows sum to 214; sensitivity seed_statewide:sw-m06 (T3-derived) total 393 [compared, cross-source, not flagged]
- sensitivity seed_t3_county 2026-09-17 (unknown): 9 county rows sum to 629; sensitivity seed_statewide:sw-m07 (T3-derived) total 767 [compared, cross-source, not flagged]
- sensitivity seed_t3_county 2026-09-21 (unknown): 3 county rows sum to 514; sensitivity seed_statewide:sw-007 (T3-derived) total 792 [compared, cross-source, not flagged]
- sensitivity seed_t3_county 2026-09-28 (unknown): 3 county rows sum to 552; sensitivity seed_statewide:sw-008 (T3-derived) total 903 [compared, cross-source, not flagged]
- sensitivity seed_t3_county 2026-10-05 (unknown): 9 county rows sum to 604; sensitivity seed_statewide:sw-010 (T3-derived) total 1004 [compared, cross-source, not flagged]

## Count definitions

- 13 statewide rows have count_definition `unknown`: curated:sw-004, curated:sw-005, curated:sw-006, curated:sw-009, sensitivity:sw-007, sensitivity:sw-008, sensitivity:sw-010, sensitivity:sw-m02, sensitivity:sw-m03, sensitivity:sw-m04, sensitivity:sw-m05, sensitivity:sw-m06, sensitivity:sw-m07
- dashboard 2026-10-05: calendar_year 1004
- dashboard 2026-10-05: since_april 992
- dashboard 2026-10-07: calendar_year 1078
- dashboard 2026-10-07: since_april 1066
- dashboard 2026-10-09: calendar_year 1136
- dashboard 2026-10-09: since_april 1124
- dashboard 2026-10-14: calendar_year 1222
- dashboard 2026-10-14: since_april 1210
- dashboard 2026-10-16: calendar_year 1260
- dashboard 2026-10-16: since_april 1248
- dashboard 2026-10-19: calendar_year 1286
- dashboard 2026-10-19: since_april 1274
- dashboard 2026-10-21: calendar_year 1317
- dashboard 2026-10-21: since_april 1305
- dashboard 2026-10-23: calendar_year 1338
- dashboard 2026-10-23: since_april 1326
- dashboard 2026-10-26: calendar_year 1360
- dashboard 2026-10-26: since_april 1348
- dashboard 2026-10-28: calendar_year 1398
- dashboard 2026-10-28: since_april 1386
- dashboard 2026-10-30: calendar_year 1426
- dashboard 2026-10-30: since_april 1414
- dashboard 2026-11-02: calendar_year 1433
- dashboard 2026-11-02: since_april 1421
- dashboard 2026-11-04: calendar_year 1467
- dashboard 2026-11-04: since_april 1455
- dashboard 2026-11-06: calendar_year 1487
- dashboard 2026-11-06: since_april 1475
- dashboard 2026-11-09: calendar_year 1505
- dashboard 2026-11-09: since_april 1493
- dashboard 2026-11-13: calendar_year 1542
- dashboard 2026-11-13: since_april 1530
- dashboard 2026-11-16: calendar_year 1561
- dashboard 2026-11-16: since_april 1549
- dashboard 2026-11-18: calendar_year 1589
- dashboard 2026-11-18: since_april 1577
- dashboard 2026-11-20: calendar_year 1631
- dashboard 2026-11-20: since_april 1619
- dashboard 2026-11-23: calendar_year 1638
- dashboard 2026-11-23: since_april 1626
- dashboard 2026-11-25: calendar_year 1679
- dashboard 2026-11-25: since_april 1667
- dashboard 2026-11-30: calendar_year 1707
- dashboard 2026-11-30: since_april 1695
- dashboard 2026-12-02: calendar_year 1771
- dashboard 2026-12-02: since_april 1759
- dashboard 2026-12-04: calendar_year 1804
- dashboard 2026-12-04: since_april 1792
- dashboard 2026-12-07: calendar_year 1820
- dashboard 2026-12-07: since_april 1808
- dashboard 2026-12-09: calendar_year 1864
- dashboard 2026-12-09: since_april 1852
- dashboard 2026-12-11: calendar_year 1906
- dashboard 2026-12-11: since_april 1894
- dashboard 2026-12-14: calendar_year 1930
- dashboard 2026-12-14: since_april 1918
- dashboard 2026-12-16: calendar_year 1961
- dashboard 2026-12-16: since_april 1949
- dashboard 2026-12-18: calendar_year 1978
- dashboard 2026-12-18: since_april 1966
- dashboard 2026-12-21: calendar_year 1984
- dashboard 2026-12-21: since_april 1972
- dashboard 2026-12-23: calendar_year 2018
- dashboard 2026-12-23: since_april 2006
- dashboard 2026-12-28: calendar_year 2040
- dashboard 2026-12-28: since_april 2028
- dashboard 2026-12-30: calendar_year 2068
- dashboard 2026-12-30: since_april 2056

## Growth steps

- 134 (2026-07-23, sensitivity sw-m05, T2) -> 379 (2026-08-21, curated sw-003, T1): doubling every 19 days over 29 days. Verify against DOH; do not smooth.
- 393 (2026-08-25, sensitivity sw-m06, T3-derived) -> 460 (2026-08-28, curated doh_release, T1): doubling every 13 days over 3 days. Verify against DOH; do not smooth.
- 624 (2026-09-09, curated doh_release, T1) -> 676 (2026-09-11, curated doh_release, T1): doubling every 17 days over 2 days. Verify against DOH; do not smooth.

## Values by month (all tiers)

- 2026-05: 23 (2026-05-06, curated doh_release, T1, calendar_year); 32 (2026-05-22, sensitivity sw-m02, T3-derived, unknown)
- 2026-06: 61 (2026-06-22, curated sw-002, T1, since_april); 84 (2026-06-26, curated doh_release, T1, calendar_year); 84 (2026-06-26, sensitivity sw-m03, T3-derived, unknown)
- 2026-07: 134 (2026-07-23, sensitivity sw-m05, T2, unknown); 114 (date to confirm, sensitivity sw-m04, T3-derived, unknown)
- 2026-08: 379 (2026-08-21, curated sw-003, T1, since_april); 393 (2026-08-25, curated doh_release, T1, calendar_year); 460 (2026-08-28, curated doh_release, T1, calendar_year); 497 (2026-08-31, curated doh_release, T1, calendar_year); 393 (2026-08-25, sensitivity sw-m06, T3-derived, unknown)
- 2026-09: 540 (2026-09-02, curated doh_release, T1, calendar_year); 624 (2026-09-09, curated doh_release, T1, calendar_year); 676 (2026-09-11, curated doh_release, T1, calendar_year); 676 (2026-09-11, curated sw-006, T1, unknown); 693 (2026-09-14, curated doh_release, T1, calendar_year); 731 (2026-09-16, curated doh_release, T1, calendar_year); 835 (2026-09-23, curated doh_release, T1, calendar_year); 890 (2026-09-25, curated doh_release, T1, calendar_year); 903 (2026-09-28, curated doh_release, T1, calendar_year); 943 (2026-09-30, curated doh_release, T1, calendar_year); 943 (2026-09-30, curated sw-009, T1, unknown); 767 (2026-09-17, sensitivity sw-m07, T3-derived, unknown); 792 (2026-09-21, sensitivity sw-007, T3-derived, unknown); 903 (2026-09-28, sensitivity sw-008, T3-derived, unknown)
- 2026-10: 977 (2026-10-02, curated doh_release, T1, calendar_year); 1004 (2026-10-05, curated doh_dashboard, T1, calendar_year); 992 (2026-10-05, curated doh_dashboard, T1, since_april); 1078 (2026-10-07, curated doh_dashboard, T1, calendar_year); 1066 (2026-10-07, curated doh_dashboard, T1, since_april); 1136 (2026-10-09, curated doh_dashboard, T1, calendar_year); 1124 (2026-10-09, curated doh_dashboard, T1, since_april); 1222 (2026-10-14, curated doh_dashboard, T1, calendar_year); 1210 (2026-10-14, curated doh_dashboard, T1, since_april); 1260 (2026-10-16, curated doh_dashboard, T1, calendar_year); 1248 (2026-10-16, curated doh_dashboard, T1, since_april); 1286 (2026-10-19, curated doh_dashboard, T1, calendar_year); 1274 (2026-10-19, curated doh_dashboard, T1, since_april); 1317 (2026-10-21, curated doh_dashboard, T1, calendar_year); 1305 (2026-10-21, curated doh_dashboard, T1, since_april); 1338 (2026-10-23, curated doh_dashboard, T1, calendar_year); 1326 (2026-10-23, curated doh_dashboard, T1, since_april); 1360 (2026-10-26, curated doh_dashboard, T1, calendar_year); 1348 (2026-10-26, curated doh_dashboard, T1, since_april); 1398 (2026-10-28, curated doh_dashboard, T1, calendar_year); 1386 (2026-10-28, curated doh_dashboard, T1, since_april); 1426 (2026-10-30, curated doh_dashboard, T1, calendar_year); 1414 (2026-10-30, curated doh_dashboard, T1, since_april); 1004 (2026-10-05, sensitivity sw-010, T3-derived, unknown)
- 2026-11: 1433 (2026-11-02, curated doh_dashboard, T1, calendar_year); 1421 (2026-11-02, curated doh_dashboard, T1, since_april); 1467 (2026-11-04, curated doh_dashboard, T1, calendar_year); 1455 (2026-11-04, curated doh_dashboard, T1, since_april); 1487 (2026-11-06, curated doh_dashboard, T1, calendar_year); 1475 (2026-11-06, curated doh_dashboard, T1, since_april); 1505 (2026-11-09, curated doh_dashboard, T1, calendar_year); 1493 (2026-11-09, curated doh_dashboard, T1, since_april); 1542 (2026-11-13, curated doh_dashboard, T1, calendar_year); 1530 (2026-11-13, curated doh_dashboard, T1, since_april); 1561 (2026-11-16, curated doh_dashboard, T1, calendar_year); 1549 (2026-11-16, curated doh_dashboard, T1, since_april); 1589 (2026-11-18, curated doh_dashboard, T1, calendar_year); 1577 (2026-11-18, curated doh_dashboard, T1, since_april); 1631 (2026-11-20, curated doh_dashboard, T1, calendar_year); 1619 (2026-11-20, curated doh_dashboard, T1, since_april); 1638 (2026-11-23, curated doh_dashboard, T1, calendar_year); 1626 (2026-11-23, curated doh_dashboard, T1, since_april); 1679 (2026-11-25, curated doh_dashboard, T1, calendar_year); 1667 (2026-11-25, curated doh_dashboard, T1, since_april); 1707 (2026-11-30, curated doh_dashboard, T1, calendar_year); 1695 (2026-11-30, curated doh_dashboard, T1, since_april)
- 2026-12: 1771 (2026-12-02, curated doh_dashboard, T1, calendar_year); 1759 (2026-12-02, curated doh_dashboard, T1, since_april); 1804 (2026-12-04, curated doh_dashboard, T1, calendar_year); 1792 (2026-12-04, curated doh_dashboard, T1, since_april); 1820 (2026-12-07, curated doh_dashboard, T1, calendar_year); 1808 (2026-12-07, curated doh_dashboard, T1, since_april); 1864 (2026-12-09, curated doh_dashboard, T1, calendar_year); 1852 (2026-12-09, curated doh_dashboard, T1, since_april); 1906 (2026-12-11, curated doh_dashboard, T1, calendar_year); 1894 (2026-12-11, curated doh_dashboard, T1, since_april); 1930 (2026-12-14, curated doh_dashboard, T1, calendar_year); 1918 (2026-12-14, curated doh_dashboard, T1, since_april); 1961 (2026-12-16, curated doh_dashboard, T1, calendar_year); 1949 (2026-12-16, curated doh_dashboard, T1, since_april); 1978 (2026-12-18, curated doh_dashboard, T1, calendar_year); 1966 (2026-12-18, curated doh_dashboard, T1, since_april); 1984 (2026-12-21, curated doh_dashboard, T1, calendar_year); 1972 (2026-12-21, curated doh_dashboard, T1, since_april); 2018 (2026-12-23, curated doh_dashboard, T1, calendar_year); 2006 (2026-12-23, curated doh_dashboard, T1, since_april); 2040 (2026-12-28, curated doh_dashboard, T1, calendar_year); 2028 (2026-12-28, curated doh_dashboard, T1, since_april); 2068 (2026-12-30, curated doh_dashboard, T1, calendar_year); 2056 (2026-12-30, curated doh_dashboard, T1, since_april)

## Capture days and Gate G2

Gate G2: **pass** (2 of 2 consecutive weeks covered by scheduled runs alone). A day covered only by a dispatched run (the backup routine or a person) is covered but not unattended; `unknown` marks captures logged before the trigger was recorded.

| Day | Status | Covered by | Catch-up next morning |
|---|---|---|---|
| Wed 2026-10-07 | covered | unknown | 0 |
| Fri 2026-10-09 | covered | unknown | 2 |
| Mon 2026-10-12 | covered | unknown | 0 |
| Wed 2026-10-14 | missed | - | 2 |
| Fri 2026-10-16 | covered | schedule, workflow_dispatch | 2 |
| Mon 2026-10-19 | covered | schedule, workflow_dispatch | 2 |
| Wed 2026-10-21 | covered | schedule, workflow_dispatch | 2 |
| Fri 2026-10-23 | covered | schedule, workflow_dispatch | 2 |
| Mon 2026-10-26 | covered | workflow_dispatch | 1 |
| Wed 2026-10-28 | covered | schedule, workflow_dispatch | 1 |
| Fri 2026-10-30 | covered | schedule, workflow_dispatch | 2 |
| Mon 2026-11-02 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-11-04 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-11-06 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-11-09 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-11-11 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-11-13 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-11-16 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-11-18 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-11-20 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-11-23 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-11-25 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-11-27 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-11-30 | covered | workflow_dispatch | 4 |
| Wed 2026-12-02 | covered | workflow_dispatch | 0 |
| Fri 2026-12-04 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-12-07 | covered | workflow_dispatch | 4 |
| Wed 2026-12-09 | covered | workflow_dispatch | 4 |
| Fri 2026-12-11 | covered | workflow_dispatch | 4 |
| Mon 2026-12-14 | covered | workflow_dispatch | 4 |
| Wed 2026-12-16 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-12-18 | covered | schedule, workflow_dispatch | 1 |
| Mon 2026-12-21 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-12-23 | covered | schedule, workflow_dispatch | 0 |
| Fri 2026-12-25 | covered | schedule, workflow_dispatch | 0 |
| Mon 2026-12-28 | covered | schedule, workflow_dispatch | 0 |
| Wed 2026-12-30 | covered | schedule, workflow_dispatch | 0 |
| Fri 2027-01-01 | covered | schedule, workflow_dispatch | 0 |

## Quarantine

- curated doh_dashboard: 23 row(s), PARSE_SCHEMA_CHANGE
- curated cdc_measles_cases_map: 2 row(s), PARSE_SCHEMA_CHANGE
- curated case_state: 2 row(s), DATE_TO_CONFIRM
- curated case_county: 402 row(s), COUNTY_COUNT_DROP
- sensitivity case_state: 2 row(s), DATE_TO_CONFIRM

_Reference: 67 Pennsylvania counties._

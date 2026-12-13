# Decisions log

Format: Decision, Why, Impact.

## Decisions

### 1. Price source (2026-12-03)
- **Decision:** Octopus Agile, product AGILE-24-10-01, region C (London), using value_inc_vat in p/kWh.
- **Why:** A real tariff for a London household. The product record showed available_to null on 13 Dec 2026, so it is still current.
- **Impact:** Results apply to this product only. Standing charge is left out, because it is the same with or without a battery.

### 2. Study window (2026-12-03)
- **Decision:** 1 Dec 2025 to 30 Nov 2026, which is 17,520 half-hours.
- **Why:** The latest full 12 months, covering every season.
- **Impact:** The year spans the April 2026 levy cut (see 7).

### 3. Environment (2026-12-12)
- **Decision:** Python 3.14, PuLP 4.x with the HiGHS solver.
- **Why:** PuLP 4 no longer bundles the CBC solver, and this combination installed and solved a test problem.
- **Impact:** PuLP 4 syntax (add_variable). Versions pinned in requirements.txt.

### 4. Raw data kept out of Git (2026-12-12)
- **Decision:** data/raw/ is in .gitignore and is not pushed.
- **Why:** It can be recreated from the scripts.
- **Impact:** Decide about data/clean/ once the demand source is chosen. Ignore it if it holds my own meter data.

### 5. Download method (2026-12-13)
- **Decision:** Scripts, not manual copying. Prices use page_size=1500 with date filters. Carbon uses date-range requests with boundary duplicates dropped and the result trimmed to the study window.
- **Why:** Reproducible, and checkable against an expected count of 17,520.
- **Impact:** Raw CSVs saved in data/raw.

### 6. Timestamps (2026-12-13)
- **Decision:** UTC everywhere. Convert to Europe/London only for charts.
- **Why:** Prices, carbon and the 2013 demand data are all UTC or GMT.
- **Impact:** Websites such as agilebuddy show UK local time, so they read 1 hour ahead during BST. Hour-of-day charts need the conversion or the summer peak appears at the wrong hours.

### 7. Price basis (2026-12-13)
- **Decision:** Use published prices as they are, including the roughly 3.5p/kWh cut from 1 April 2026.
- **Why:** It is what a household actually paid.
- **Impact:** Dec to Mar prices are about 3.5p higher than the same slots would be after April. Savings should change little because the shift is roughly uniform. Optional check: re-run with 3.5p subtracted from pre-April slots. The 3.5p is approximate: Octopus's page confirms the levy change, but the Agile figure comes from its customer email as quoted on forums.

### 8. Carbon source (2026-12-13)
- **Decision:** London regional carbon intensity (region 13), using the forecast value in gCO2/kWh.
- **Why:** London-specific grid mix, and it is the field the plan uses.
- **Impact:** Values are forecasts, not measured actuals.
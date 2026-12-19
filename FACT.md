# Fact check: us-average-prices

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/ap.data.3.Food`, `ap.data.2.Gasoline`, `ap.data.1.HouseholdFuels` (series APU0000 + item code): eggs 708111 Jan 1980 0.879, Sep 2015 2.966 (2015 max), Jan 2023 4.823, Mar 2025 6.227 (all-time max), Nov 2025 2.860, Nov 2026 2.301 (-20%); 2010-2019 mean 1.795. Diesel 74717 begins Jan 1998, max Oct 2026 6.496, Nov 2025 3.911, Nov 2026 6.253 (+60%). Regular gasoline 74714 max Jun 2022 5.058, Nov 2025 3.228, Nov 2026 3.948 (+22%). Whole milk gallon 709112 max Jun 2026 4.317. White bread 702111 max Jan 2024 2.033, Nov 2026 1.875. 160 U.S. city average items; 57 with a Nov 2026 price; Oct 2025 has values only for gasoline 74714, 74715, 74716 (others "-", footnote X, shutdown); 77 dash rows dropped in all. 44,309 rows.

Claims not in the data: the licence (BLS copyright page), the CPI release timing.

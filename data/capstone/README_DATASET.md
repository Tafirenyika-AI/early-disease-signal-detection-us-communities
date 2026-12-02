# U.S. County Drug Overdose Mortality Panel, 1999–2024

## Scope

This folder contains an annual county/county-equivalent panel for the 50 U.S. states and the District of Columbia.

- Years: 1999–2024 (26 years)
- Harmonized county/county-equivalent identifiers: 3,142
- Panel rows: 81,692
- Geography: county of residence
- Outcome: drug overdose (poisoning) deaths of any intent
- ICD-10 underlying-cause definition: X40–X44, X60–X64, X85, Y10–Y14
- U.S. territories are excluded from this capstone panel.

The dataset is intentionally suppression-aware. CDC suppresses county cells with 1–9 deaths. Those values are never invented.

## Files

The data are split only because the ChatGPT GitHub connector rejected a single ~5.3 MB upload. The six CSV parts have identical columns and together form one continuous panel.

- us_county_overdose_mortality_1999_2003.csv
- us_county_overdose_mortality_2004_2008.csv
- us_county_overdose_mortality_2009_2013.csv
- us_county_overdose_mortality_2014_2018.csv
- us_county_overdose_mortality_2019_2023.csv
- us_county_overdose_mortality_2024_2024.csv
- validation_by_year.csv
- merge_dataset.py

Run `python merge_dataset.py` from this folder to create:
`us_county_overdose_mortality_1999_2024.csv`.

## Column dictionary

| Column | Meaning |
|---|---|
| county_fips | Five-digit county/county-equivalent FIPS/GEOID used by the harmonized source index |
| state_fips | Two-digit state FIPS prefix |
| state | State name |
| county | County/county-equivalent name |
| year | Calendar year |
| deaths_cdc_published | Strict CDC-published count. Blank where CDC suppressed 1–9 deaths or where an alternative official source filled a CDC-hidden cell. Use this as the clean observed-count target. |
| deaths_best_official | Best available official count. Includes CDC-published counts and exact fills from approved official state/NCHS sources where the CDC county cell was hidden. Blank if still suppressed/unavailable. |
| suppressed_by_cdc | 1 if the CDC county cell was suppressed (including cells later filled by an official alternative source), otherwise 0 |
| official_fill | 0 if no alternative official fill was used; positive value means the harmonized source supplied an official fill for a CDC-hidden cell |
| crude_rate_observed | Published/observed crude rate per 100,000. Blank when the available rate is modeled rather than observed |
| crude_rate_modeled | CDC modeled rate per 100,000 for a suppressed low-count cell in recent CDC injury-dashboard data. Keep separate from the observed target |
| rate_is_modeled | 1 when `crude_rate_modeled` is a CDC model-based rate |
| data_available | 1 when the source contains count/suppression/rate information for that county-year; 0 for geography-year combinations with no applicable record |
| primary_source | Main CDC series used for that period |

## Recommended capstone target

For a defensible next-year forecasting model, use `deaths_cdc_published` and/or `crude_rate_observed` as observed outcomes.

Do **not** silently replace suppressed deaths with the modeled rate. If you choose to use `deaths_best_official`, report that some CDC-hidden cells were recovered from other official state/NCHS sources and use `official_fill` as a provenance flag.

A practical modeling rule is:
- observed target row: `deaths_cdc_published` is not blank;
- suppressed target row: `suppressed_by_cdc == 1`;
- recent modeled-rate row: `rate_is_modeled == 1`.

## Primary provenance

1999–2020:
CDC WONDER, Underlying Cause of Death. County of residence, annual grain. CDC suppresses statistics representing 1–9 deaths.

2021–2024:
CDC Mapping Injury, Overdose, and Violence – County, based on NCHS/NVSS. Annual Drug_OD county counts are used; when counts are 1–9, the count is suppressed and CDC may provide a Bayesian modeled rate. The modeled rate is stored separately.

The panel was assembled from the public official-source build in din0c1ub/MortalGIS, whose source registry gives CDC WONDER priority for 1999–2020 and CDC Mapping Injury, Overdose, and Violence for later overdose data. The early years were independently checked against the Plotly CDC-WONDER archive and a second raw CDC WONDER county-year export covering 2008–2017.

## Official source links

- CDC WONDER mortality: https://wonder.cdc.gov/deaths-by-underlying-cause.html
- CDC UCD 1999–2020 help: https://wonder.cdc.gov/wonder/help/ucd.html
- CDC UCD 2018–2024 help: https://wonder.cdc.gov/wonder/help/ucd-expanded.html
- CDC Mapping Injury, Overdose, and Violence – County: https://data.cdc.gov/d/psx4-wq38

## Important geography note

The panel uses a harmonized union of county/county-equivalent identifiers used by the source build. County-equivalent definitions change over time (for example, Connecticut's transition to planning regions). Therefore, some geography-year combinations legitimately have `data_available=0`. Do not treat those as zero deaths.

## Validation

See `validation_by_year.csv` for each year's panel row count, number of CDC-published counts, suppressed cells, official fills, observed-rate cells, modeled-rate cells, and no-data cells.

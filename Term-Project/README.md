# Regional and Temporal Variation in Adult Coral Colony Size and Condition Across the Florida Reef Tract (2016-2024)

**Course:** ENVS 5726: Fundamentals of Data (Term Project)  
**Author:** Brandon Wolk  

## Overview
This project evaluates whether distance from urbanized coastlines and inclusion inside a remote marine reserve protect reef-building corals from regional die-offs across the Florida Reef Tract. Using National Oceanic and Atmospheric Administration (NOAA) Coral Reef Conservation Program demographic survey data collected between 2016 and 2024, this analysis compares adult coral populations across three management regions:
* **Southeast Florida (`SEFCRI`):** Nearshore reefs bordering dense coastal urbanization (`n = 7,724` adult colonies; `268` stations).
* **Florida Keys (`FLK`):** Intermediate island-arc reef system (`n = 17,696` adult colonies; `510` stations).
* **Dry Tortugas (`Tortugas`):** Remote, federally protected offshore marine reserve ~110 km west of Key West (`n = 19,738` adult colonies; `439` stations).

## Data Lineage and Methods
1. **API Ingestion and Cleaning:** Extracted 21 variables across `122,268` raw survey records (`2016-2024`) from the NOAA NCEI ERDDAP server (`CRCP_Coral_Demographic_Survey_Florida`), stripped secondary units header rows, standardized UTC timestamps, and archived the full audit trail in `Florida_Reef_Coral_Analysis_Lineage-v3.xlsx`.
2. **Validation and Filtering:** Automated Python checks confirmed zero date mismatches, documented `27,963` structural transect duplicates, and excluded `77,110` unmeasured juvenile (`JUV = 1`) and species-absence (`N = 0`) rows to isolate `45,158` measured adult colonies across `1,217` unique stations (`PRIMARY_SAMPLE_UNIT`). Pandemic-related sampling gaps in `2020` (`SEFCRI` only, `n = 1,524`) and `2021` (`FLK` `n = 261`, `SEFCRI` `n = 72`) were retained and tracked explicitly by region-year.
3. **Statistical Analysis and Confounding Control:** Applied non-parametric Kruskal-Wallis $H$ tests (with epsilon-squared $\varepsilon^2$), Pearson Chi-square ($\chi^2$) tests (with Cramér's $V$), and Bonferroni-corrected pairwise post-hoc tests (Mann-Whitney $U$ with rank-biserial $r$; $2 \times 2$ $\chi^2$ with odds ratios). All omnibus tests were repeated on a shared subset of `17` coral species with at least 30 measured adults in every region to rule out Simpson's paradox.

## Key Findings
* **Offshore Reserves Preserve Colony Size:** Adult colony maximum diameter followed a consistent spatial order (`Tortugas > FLK > SEFCRI`; Kruskal-Wallis $H = 1,000.15, p < 0.001, \varepsilon^2 = 0.022$), with pooled median diameters of `11.00 cm` (`IQR = 14.00 cm`) in `Tortugas`, `10.00 cm` (`IQR = 10.00 cm`) in `FLK`, and `8.00 cm` (`IQR = 8.50 cm`) in `SEFCRI`. All pairwise differences remained significant after Bonferroni correction ($p_{\text{Bonf}} < 0.001$), and the regional gradient held within the 17 shared species ($H = 637.33, p < 0.001$).
* **Remote Reserves Delay, but Do Not Prevent, Disease Outbreaks:** Stony coral tissue loss disease (SCTLD) peaked in `SEFCRI` in 2016 (`13.33%`) before dropping below `1.00%` in subsequent years, leaving a shifted baseline of smaller surviving colonies. After SCTLD arrived in `Tortugas` in May 2021, disease odds jumped **8.70-fold** (`5.90%` in 2021-2024 vs. `0.72%` in 2016-2018; $\chi^2 = 402.38, p < 0.001$), concentrated in foundational boulder and brain corals including *Orbicella franksi* (`18.91%`), *Dichocoenia stokesii* (`18.42%`), *Pseudodiploria strigosa* (`16.36%`), and *Orbicella faveolata* (`16.02%`), pushing average old mortality from `12.19%` (2018) to `19.92%` (2024).
* **Marine Reserves Cannot Buffer Marine Heatwaves:** Thermal bleaching affected `19.84%` of all observed colonies overall, with `Tortugas` (`22.25%`) experiencing ~30% higher bleaching odds than `FLK` (`18.00%`, $\text{OR} = 1.30$) and `SEFCRI` (`17.87%`, $\text{OR} = 1.32$). Tract-wide bleaching odds jumped **1.61-fold** in 2024 (`25.70%` vs. `17.68%` in 2016-2022; $\chi^2 = 358.36, p < 0.001$), peaking at `31.35%` in `Tortugas` and `23.02%` in `FLK`.

## Repository Contents
* `Florida_Reef_Coral_Analysis.ipynb`: End-to-end Google Colab notebook containing data ingestion, validation checks, statistical tests, and figure generation.
* `Florida_Reef_Coral_Analysis_Lineage-v3.xlsx`: Compiled multi-tab audit workbook containing raw validation logs, annual summaries, shared-species controls, and omnibus test results.
* `05_advanced_stats_and_posthoc.csv`: Bonferroni-corrected pairwise Mann-Whitney $U$ and $2 \times 2$ Chi-square odds ratio results.

## How to Reproduce
1. Open `Florida_Reef_Coral_Analysis.ipynb` in Google Colab (or any Python 3.10+ environment with `pandas`, `numpy`, `scipy`, `matplotlib`, `geopandas`, `shapely`, and `openpyxl` installed).
2. Run all cells top-to-bottom. The script pulls the live 2016-2024 dataset directly from the NOAA NCEI ERDDAP server, runs all validation checks and statistical tests, and regenerates the figures, `Florida_Reef_Coral_Analysis_Lineage-v3.xlsx`, and `05_advanced_stats_and_posthoc.csv`.

## References
* Dobbelaere, T., Holstein, D. M., Muller, E. M., Gramer, L. J., McEachron, L., Williams, S. D., & Hanert, E. (2022). Connecting the dots: Transmission of stony coral tissue loss disease from the Marquesas to the Dry Tortugas. *Frontiers in Marine Science*, 9, 778938. https://doi.org/10.3389/fmars.2022.778938
* Hughes, T. P., Kerry, J. T., Connolly, S. R., Baird, A. H., Eakin, C. M., Heron, S. F., Hoey, A. S., Hoogenboom, M. O., Jacobson, M., Liu, G., Pratchett, M. S., Skirving, W., & Torda, G. (2019). Ecological memory modifies the cumulative impact of recurrent climate extremes. *Nature Climate Change*, 9(1), 40-43. https://doi.org/10.1038/s41558-018-0351-2
* Muller, E. M., Sartor, C., Alcaraz, N. I., & van Woesik, R. (2020). Spatial epidemiology of the stony-coral-tissue-loss disease in Florida. *Frontiers in Marine Science*, 7, 163. https://doi.org/10.3389/fmars.2020.00163
* Neely, K. L., Nowicki, R. J., Dobler, M. A., Chaparro, A. A., Miller, S. M., & Toth, K. A. (2024). Too hot to handle? The impact of the 2023 marine heatwave on Florida Keys coral. *Frontiers in Marine Science*, 11, 1489273. https://doi.org/10.3389/fmars.2024.1489273
* Precht, W. F., Gintert, B. E., Robbart, M. L., Fura, R., & Van Woesik, R. (2016). Unprecedented disease-related coral mortality in southeastern Florida. *Scientific Reports*, 6, 31374. https://doi.org/10.1038/srep31374
* Walton, C. J., Hayes, N. K., & Gilliam, D. S. (2018). Impacts of a regional, multi-year, multi-species coral disease outbreak in Southeast Florida. *Frontiers in Marine Science*, 5, 323. https://doi.org/10.3389/fmars.2018.00323

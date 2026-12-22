# Film Production Budgets, Box Office, and Revenue Concentration

[Read the interactive report](https://nicolas6060606-dotcom.github.io/movie-budget-box-office/)

Among 2,199 films with usable budget and gross records in Kaggle's historical TMDB snapshot, bigger production budgets tracked higher reported box office. Amounts are interpreted as nominal USD. The highest and lowest budget quintiles differed by 0.152× in median gross-to-budget ratio. The 95% interval crosses zero, and the ordering reversed when the historical window was broadened and tiers were re-formed. The highest tier recorded higher 1× and 2× shares, and the lowest tier recorded a higher 3× share.

On the same films, **reported gross was more concentrated than budget**. The Ginis were **0.631** and **0.508**, respectively. The highest-grossing 10% accounted for **46.97%** of recorded gross. These are sample shares across titles.

## Research questions

1. How strongly is production budget associated with reported box-office gross?
2. How do typical gross-to-budget ratios and their spread differ across budget tiers?
3. What share of each tier reaches 1×, 2× and 3× the production budget?
4. How sensitive are these findings to release year, genre, extremes and grouping?
5. How concentrated are recorded budgets and grosses, and how do the shares vary by budget tier, release year and genre?

The [core notebook](analysis.ipynb) covers the first four questions. The [concentration notebook](concentration.ipynb) addresses the fifth and can run independently after the same data setup.

## Data and scope

The analysis uses the movies CSV from Kaggle's **TMDB 5000 Movie Dataset, version 2**. The file contains 4,803 records and 20 columns. Dated rows span 1916–2017. The primary sample includes 2,199 films marked Released with valid dates from 2000–2015 and with production budget and reported gross each at least 1,000. The window narrows cross-era comparisons and ends before the thin 2016 cohort of 104 raw rows and single 2017 row. The broader, screened sample has 3,210 films dated 1916–2016. [Kaggle dataset and field notes](https://www.kaggle.com/tmdb/tmdb-movie-metadata?select=tmdb_5000_movies.csv)

The project treats TMDB's reported amounts as nominal USD and gross as intended worldwide box office. The publisher flags uncertainty about whether these conventions apply to every record. Zero amounts are treated as unverified. The amounts are unadjusted for inflation. See the [source, license and field notes](data/README.md) and the [sequential cleaning log](data/cleaning_log.csv).

**Gross-to-budget ratio** is reported gross divided by production budget. It measures reported theatrical gross per production budget dollar. Actual studio receipts depend on the distribution and exhibition agreements. Calculating profit or ROI requires those receipts, other revenue streams and all-in costs, including marketing, distribution and financing. The three thresholds describe recorded box-office multiples. [AMC annual filing, film exhibition and licensing](https://www.sec.gov/Archives/edgar/data/1411579/000141157926000016/amc-20251231x10k.htm)

## Findings · budgets, reported gross and ratios

| Budget quintile | Observed budget range | Films | Median gross | Median ratio | Ratio IQR | ≥1× | ≥2× | ≥3× |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Q1 | $7K–$11M | 444 | $10.15M | 2.383× | 6.587× | 67.1% | 55.2% | 45.3% |
| Q2 | $12M–$24M | 448 | $33.09M | 1.936× | 2.892× | 69.0% | 48.4% | 34.8% |
| Q3 | $25M–$40M | 482 | $63.82M | 2.086× | 2.549× | 73.9% | 50.6% | 33.2% |
| Q4 | $41M–$75M | 415 | $104.48M | 1.844× | 2.118× | 74.0% | 45.5% | 25.8% |
| Q5 | $76M–$380M | 410 | $301.73M | 2.535× | 2.315× | 87.1% | 65.4% | 36.8% |

- **Absolute gross.** The Spearman correlation was **0.720**. Overall median budget was **$30.00M**, median gross was **$62.77M**, and median gross-to-budget ratio was **2.128×**. Median gross increased at each step from Q1 to Q5.
- **Relative performance.** The Q5–Q1 median ratio difference was **0.152×** with a 95% bootstrap interval of **−0.501 to 0.551×**. The tier medians show no monotonic progression. Spearman's rho for budget and the ratio was **0.005**.
- **Spread.** The Q1 ratio interquartile range was **6.59×**, compared with **2.31×** in Q5. The ratio's 75th percentile was 12.15 times its 25th percentile in Q1 and 2.45 times in Q5. Q5 also had a narrower multiplicative spread in every endpoint sensitivity comparison. These are within-sample dispersion measures.
- **Year and genre adjustment.** The budget-only log–log elasticity was **0.966**. With release-year indicators and multi-label genre controls, it was **0.950** (HC3 95% interval **0.863–1.037**). Both fits use the same **2,198** genre-known films. The fitted gross multiplier for a budget doubling was approximately **1.93×**. Proportional growth remains compatible with the interval.
- **Influence of one film.** Within the original Q1 tier, *Paranormal Activity* (TMDB ID 23827) accounts for **74.4%** of the sum of the individual ratios. Omitting this film at fixed group boundaries changes the mean from **39.03× to 10.02×** and the median from **2.383× to 2.382×**. The data notes show how the film's reported budget differs between sources. The snapshot values are retained.
- **Sensitivity.** Excluding the top 1% of grosses reduced the Q5–Q1 median gap to **0.006×**. Within-release-year ranks gave **0.069×** and fixed-dollar bands **0.057×**. Across 1916–2016, the lowest quintile had a **3.906×** median and the highest had **2.353×**. Excluding the top 1% of ratios reduced the recomputed lowest tier's mean from **39.03×** to **4.49×**. The lowest endpoint group reached 3× more often across all specifications shown.

For benchmarking comparable films, it helps to look at the typical gross, the lower quartile and several ratio thresholds together. A low 25th percentile and a long upper tail can coexist, as they do in Q1. Estimating a film's financial downside would also require title-specific cash flows and costs.

## Findings · concentration of reported amounts

| Top group | Films selected of 2,199 | Budget share, sorted by budget | Gross share, sorted by gross | Gross share of 2,313, budget unrestricted |
| --- | ---: | ---: | ---: | ---: |
| 1% | 22 | 5.45% | 9.35% | 9.92% |
| 5% | 110 | 20.49% | 31.08% | 31.89% |
| 10% | 220 | 34.69% | 46.97% | 47.87% |
| 20% | 440 | 53.73% | 65.67% | 66.51% |

- **Ranking.** Each measure is ranked separately. Select the ceiling of the cohort size times the target fraction, breaking cutoff ties by ascending TMDB ID. The expanded gross sample selects 24, 116, 232 and 463 films at the four cutoffs.
- **Budget tiers.** Q5 contained **18.64%** of the paired films and accounted for **51.52%** of their reported production budget and **55.03%** of their reported gross. Q1 contained **20.19%** of films and accounted for **3.98%** of their gross. A tier's dollar share reflects its total gross. The core study's ratio median weights each film equally.
- **Observed gross coverage.** The gross screen retained 2,313 films and added 114 beyond the paired sample. Those titles contributed **0.95%** of that cohort's recorded gross. Its gross Gini was **0.641**. Another **1,068** dated window releases lacked usable gross. The effect of missing gross remains unknown.
- **Years and genres.** Gross Gini ranged from **0.540 in 2000** to **0.686 in 2009**. Among 13 overlapping genre labels with at least 100 paired films, it ranged from **0.495 for Horror** to **0.623 for Drama** using approximate 2015 USD. For Horror, gross Gini was below its budget Gini of **0.518**. These comparisons are descriptive and coverage and title mix can vary.
- **Robustness.** On identical film rows within each scenario, gross Gini exceeded budget Gini with all positive pairs, stricter floors, separate trims by gross or budget, and removal of TMDB ID 23827. Using approximate 2015 USD gave **0.626 vs 0.506**. Trimming the 22 largest grosses reduced the gross Gini to **0.610** and the top 10% gross share to **43.96%** of the remaining cohort's gross.

The concentration measures show inequality in recorded amounts across film titles. Estimating industry market share, monopoly or firm-level market power would require broader coverage, market and company definitions, and ownership and competitive data.

## Methods and limitations

- **Cleaning.** Require a unique TMDB ID, released status and valid date. Screen financial fields for positive finite amounts and apply the primary floor. The Notebook shows overlapping raw flags and mutually exclusive step-by-step counts. Repeating the screen with all positive pairs and with a $10,000 floor tests sensitivity to tiny entries.
- **Grouping and uncertainty.** Compute quintiles from nominal budget and keep ties together. Report means, medians, standard deviations and quartiles. Use 5,000 seeded bootstrap resamples for median and endpoint-gap intervals, keeping the cutoffs fixed. Use Wilson intervals for the 15 threshold proportions. Intervals summarize within-sample uncertainty under film-level sampling assumptions.
- **Regression.** Use rank and Pearson correlations and two log–log OLS specifications with HC3 standard errors. The one film without genre labels remains in the descriptive sample. Giving it a dedicated regression dummy would yield leverage of one and invalidate HC3. The fits enforce full rank and leverage below one and check the calculated standard errors and intervals. Release year enters as a categorical control and genres are multi-label. With the same design, the log-ratio slope equals the gross elasticity minus one.
- **Sample coverage.** The curated historical snapshot was migrated from an earlier title list and has no published probability sampling frame. Among 3,381 dated releases in the primary window, 1,172 (34.7%) had at least one zero amount, including 656 with both zero. The 2,209 with positive amounts had a median of 531 TMDB votes and the other 1,172 had a median of 37. This shows observable attention differs. The impact on slopes and threshold shares is unknown. Varying positive floors assesses small positive amounts. The excluded zero-coded films remain unobserved in these comparisons.
- **Measurement and inference.** The files lack currency, market coverage, marketing, screen count, studio receipts and other controls such as franchise status. Year controls and within-year ranks reduce some cross-era comparability issues. Nominal budgets and grosses remain as reported. The data are observational and the findings apply to qualifying titles in this sample. Additional uncertainty comes from measurement error, selective inclusion and potential dependence between related films.
- **Concentration and inflation.** The Lorenz curves order amounts from smallest to largest, accumulate film and amount shares, and use trapezoid integration to calculate the sample Gini. The project tests equality, a singleton, a one-film concentration case, and invariance to positive scaling. The annual CPI-U sensitivity applies a U.S. consumer price index by snapshot release year to both fields. That is an approximation for production spending dates and internationally earned grosses. Within-year Ginis and shares are insensitive to a common annual multiplier. [U.S. Census Bureau Gini explanation](https://www.census.gov/topics/income-poverty/income-inequality/about/metrics.html) · [BLS CPI-U annual averages](https://www.bls.gov/regions/northeast/data/consumerpriceindex_us_table.htm)

## Figures

![Reported gross vs. production budget with a log–log fit](figures/03_budget_vs_gross.png)

The line is estimated on the log-gross scale using 2,198 genre-known films. The scatter includes all 2,199 descriptive observations.

![Threshold shares by budget quintile with Wilson intervals](figures/06_threshold_shares.png)

Wilson intervals apply to each observed tier-by-threshold share.

[Budget distribution](figures/01_budget_distribution.png) · [Gross distribution](figures/02_gross_distribution.png) · [Ratio boxplot](figures/04_ratio_boxplot.png) · [Median ratio comparison](figures/05_ratio_medians.png)

![Lorenz curves for production budget and reported gross](figures/concentration/01_lorenz_curves.png)

[Top shares](figures/concentration/02_top_shares.png) · [Budget tier shares](figures/concentration/03_budget_tier_shares.png) · [Gini by release year](figures/concentration/04_gini_by_year.png) · [Gini by genre label](figures/concentration/05_gini_by_genre.png)

## Reproduce the study

Use **Python 3.12**. Clone or download this repository, open a terminal in the folder containing this README, and create a virtual environment. If the operating system has a different default Python, use the command or executable for your Python 3.12 installation to create the environment.

Verified on Windows 11 with Python **3.12.16**, ipykernel **7.4.0**, JupyterLab **4.4.3**, and nbconvert **7.16.6**.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe download_data.py
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace analysis.ipynb
.\.venv\Scripts\python.exe -m nbconvert --to notebook --execute --inplace concentration.ipynb
~~~

On macOS or Linux, use `python3.12 -m venv .venv` and replace `.\.venv\Scripts\python.exe` in the remaining commands with `.venv/bin/python`.

The downloader verifies the exact CSV by SHA-256 and stores it at `data/raw/tmdb_5000_movies.csv`. If the download URL is unavailable, follow the [manual download instructions](data/README.md). The repository omits the raw film CSV and includes the annual BLS CPI-U values. Both notebooks include their executed results, and all eleven PNGs are included separately.

To open JupyterLab, run `.\.venv\Scripts\python.exe -m jupyterlab` on Windows or `.venv/bin/python -m jupyterlab` on macOS or Linux. Open each notebook, choose the project Python 3 kernel and use **Restart Kernel and Run All Cells**. Re-execution regenerates the PNGs and the core cleaning log.


## Project notes

The static report in `docs/` uses the rounded results printed by the two notebooks. Its controls switch between computed groups and thresholds. To preview it locally, open `docs/index.html`. When changing the sample, rerun both notebooks and update the corresponding report values and README tables.

OpenAI Codex assisted with code generation, data checks, statistical review, writing, visualization and site implementation. The notebooks include the screening rules, model diagnostics, numerical checks and results.

Data from [The Movie Database](https://www.themoviedb.org/) via the Kaggle TMDB 5000 snapshot. This product uses the TMDB API but is not endorsed or certified by TMDB.

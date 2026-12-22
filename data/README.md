# Data source and audit trail

## Retrieve the source snapshot

Run `python download_data.py` from the project folder. The script downloads the Kaggle v2 ZIP, opens the named CSV member and verifies it before writing. The anonymous download was tested on 2026-11-27 with no paid access, credentials or TMDB API key. The ZIP contained 9,317,430 bytes. [Dataset version 2 archive](https://www.kaggle.com/api/v1/datasets/download/tmdb/tmdb-movie-metadata?datasetVersionNumber=2)

For manual setup, visit the Kaggle page, select dataset version 2, and download the archive. Extract only `tmdb_5000_movies.csv` to `data/raw/`, creating that subfolder if needed. Run `python download_data.py` to verify the file. The ZIP's credits file is unused. [Kaggle dataset page](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

| Snapshot detail | Verified value |
| --- | --- |
| Movie file | `tmdb_5000_movies.csv` |
| CSV size | 5,698,602 bytes |
| CSV SHA-256 | `1e0584a8dd374120e4ed4f2b81f0d2bd0eb95a554708e4a350d00ed5c46d2825` |
| Downloaded ZIP SHA-256 | `0342a9748128f44e6a58e96af19d918478af73a8976b142aa4e7e0aa3c50ef1b` |
| Raw shape | 4,803 rows × 20 columns |
| Dated raw release years | 1916–2017 |
| Primary sample | 2,199 films, 2000–2015 |
| Broader screened sample | 3,210 films, 1916–2016 |

Kaggle lists the license as **Other (specified in description)**. The publisher describes deriving the snapshot from the TMDB API. TMDB's FAQ permits free noncommercial API use with attribution. The project uses the historical file for noncommercial research and directs users to the original source to obtain it. The repository excludes the original dataset, and Git ignores the local raw directory. [Kaggle description and license](https://www.kaggle.com/tmdb/tmdb-movie-metadata?select=tmdb_5000_movies.csv) · [TMDB FAQ and attribution terms](https://developer.themoviedb.org/docs/faq)

## Fields used

| Source field | Role |
| --- | --- |
| `id`, `title` | Unique TMDB ID and display title |
| `budget` | Reported production budget |
| `revenue` | Reported box-office gross, renamed to `gross` |
| `release_date` | Parsed date used to derive release year |
| `status` | Retain films marked Released |
| `genres` | JSON array used for genre indicators |
| `vote_count` | Compare the reporting groups' median count of TMDB votes |

The analysis assumes nominal USD and treats `revenue` as intended worldwide gross. The CSV has no per-row currency or geography flags, and the publisher raises both questions in its field notes. The external comparisons below document discrepancies. The CSV remains the source for all calculations. [Kaggle field notes](https://www.kaggle.com/tmdb/tmdb-movie-metadata?select=tmdb_5000_movies.csv)

| TMDB ID and title | Original snapshot fields | The Numbers cross-check | Primary treatment |
| --- | --- | --- | --- |
| 14844 · *Chasing Liberty* | 2004-01-09, budget 23,000,000, gross 12 | U.S. theatrical release in 2004, USD 12,291,975 worldwide gross | Excluded by gross floor |
| 23827 · *Paranormal Activity* | 2007-09-14, budget 15,000, gross 193,355,800, ratio 12,890.39× | 2009 U.S. theatrical release, USD 450,000 budget, USD 194,183,034 worldwide gross, ratio about 431.5× | Retained, with a fixed-Q1 influence check |

The scope of the budget discrepancy and the detailed reporting conventions are unknown. [Chasing Liberty](https://www.the-numbers.com/movie/Chasing-Liberty) · [Paranormal Activity](https://www.the-numbers.com/movie/Paranormal-Activity-%282009%29)

## Cleaning record

The [generated sequential cleaning log](cleaning_log.csv) accounts for every input row. Overlapping raw flags include 1,037 zero budgets, 1,427 zero grosses, and 890 rows with both zero. Among 3,381 dated releases in the primary window, 1,172 (34.7%) had at least one zero, including 656 with both zero. Another 10 of the 2,209 positive pairs were excluded by the 1,000 floor. The positive-pair group had a median of 531 TMDB votes versus 37 elsewhere in the window. The curated title list and selective amount reporting restrict inference to the observed sample. Retained amounts are used as reported.

IMDb's public schema provides title and genre metadata and omits production budget and gross. The Numbers offers film pages and charts, and its structured API is a paid feature. The project uses Kaggle's single reproducible download and consulted The Numbers for the two spot examples above. [IMDb public schema](https://data.imdb.com/non-commercial-datasets/) · [The Numbers data services](https://www.the-numbers.com/data-services)

## Concentration samples and CPI-U

The paired analysis uses the same 2,199 films as the core descriptive study. The gross sensitivity retains all 2,313 releases in the window with reported gross of at least 1,000 regardless of budget. The other 1,068 dated releases have no usable gross at that floor. Both analyses use one record per film. They apply to the historical film list and its observed amounts.

The [bundled CPI-U table](cpi_u_annual_2000_2015.csv) copies the annual average column for 2000–2015 from the Bureau of Labor Statistics U.S. city average, all items, not seasonally adjusted CPI-U table (series CUUR0000SA0, index base 1982–1984 = 100). Multiply each amount by CPI-U for 2015 (237.017) divided by CPI-U for its snapshot release year. This gives an approximate 2015-dollar sensitivity, with no claim about the precise timing or geography of the underlying transactions. [BLS annual averages](https://www.bls.gov/regions/northeast/data/consumerpriceindex_us_table.htm) · [BLS series definitions](https://www.bls.gov/cpi/factsheets/cpi-series-ids.htm)

BLS publishes the index values as public-domain material. [BLS copyright information](https://www.bls.gov/opub/copyright-information.htm)

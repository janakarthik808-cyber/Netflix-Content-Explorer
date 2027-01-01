# Netflix Content Explorer — Pro Edition
**An Interactive, Menu-Driven Python Data Analysis System with Advanced Analytics, Charts & Dashboard**

> A complete minor-project submission: the exact required 1–11 menu is preserved, plus a 15-module Pro Analytics Suite, 7 visual charts, a self-contained HTML dashboard, 20+ CSV exports, a 29-section academic report, and an executed Jupyter Notebook with zero errors.

---

## 1. Project Overview
Netflix Content Explorer — Pro Edition loads the real Netflix Movies and TV Shows dataset (7,787 rows × 12 columns), applies a documented cleaning pipeline (7,777 rows remaining), and presents the catalogue through a polished, color-aware terminal interface. It answers practical questions such as Movies vs TV Shows, top producing countries, genres, ratings, yearly additions, keyword search, year filtering, and NumPy statistics — then goes further with cross-tabulations, duration/seasonality analysis, smart filtering, similarity recommendations, visual charts, and an HTML dashboard.

## 2. Problem Statement
Netflix contains thousands of movies and television shows from different countries, genres, ratings, and release years. Manual analysis is time-consuming and error-prone because multi-country/multi-genre cells are comma-packed and several fields have missing values. This project automates cleaning, statistical analysis, and interactive reporting in a reproducible Python application.

## 3. Objectives
- Load and inspect the dataset with Pandas; identify and handle missing values exactly as specified
- Clean the data and extract `year_added` with verification
- Implement all 10 required analysis functions and the exact 1–11 menu (both `0` and `11` exit)
- Validate all user input (invalid menu, empty keyword, non-numeric/out-of-range year)
- *(Pro)* Add executive KPIs, data-quality audit, cross-analyses, duration analytics, country deep-dive, seasonality, 7-filter smart search, rule-based recommender
- *(Pro)* Generate PNG charts, an HTML dashboard, CSV exports, and a full academic report

## 4. Dataset
- **Name:** Netflix Movies and TV Shows (Netflix Titles Dataset)
- **Platform:** Kaggle — https://www.kaggle.com/datasets/shivamb/netflix-shows
- **File used:** `dataset/netflix_titles.csv`
- **Size (raw):** 7,787 rows × 12 columns → **7,777 rows after cleaning**
- **Columns:** `show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description`

> The included CSV is a real public copy of the dataset with the exact Kaggle schema. You can replace it with your own Kaggle-downloaded `netflix_titles.csv`.

## 5. Technologies Used
Python 3.10+ · Pandas · NumPy · Matplotlib · Jupyter Notebook · VS Code

Install everything with `pip install -r requirements.txt`.

## 6. Project Structure
```
Netflix_Content_Explorer/
    dataset/
        netflix_titles.csv                 # Real dataset (7,787 rows x 12 columns)
    notebooks/
        netflix_analysis.ipynb             # Executed notebook: core + Pro cells (35 cells, 0 errors)
    output/
        analysis_results.txt               # Core analysis summary + 3 key insights
        sample_run.txt                     # Scripted run of all 10 options + invalid inputs
        demo_run.txt                       # Non-interactive core demo
        pro_suite_run.txt                  # Full Pro Suite execution transcript
        charts/                            # 6 Matplotlib charts + notebook_overview.png
        screenshots/                       # 4 terminal screenshots from actual runs
        exports/                           # 20+ CSV exports (cleaned data, audit, crosstabs, filters)
    reports/
        PROJECT_REPORT.md                  # Complete 29-section academic project report
        Netflix_Pro_Dashboard.html         # Self-contained HTML dashboard (embedded charts)
    netflix_explorer.py                    # Core app: exact required 1-11 menu
    advanced_suite.py                      # Pro Analytics Suite: 14 advanced modules
    run_project.bat                        # Windows one-click launcher
    requirements.txt
    README.md
    PRO_FEATURES_GUIDE.md                  # Detailed Pro feature comparison & module guide
    STEP_BY_STEP_VS_CODE_GUIDE.md          # Full VS Code execution guide
```

## 7. Quick Start
```powershell
pip install -r requirements.txt

# Core application (exact required 1-11 menu)
python netflix_explorer.py

# Core: scripted verification of all 10 options + invalid inputs + exit via 0
python netflix_explorer.py --scripted

# Core: quick non-interactive demo
python netflix_explorer.py --demo

# Pro Suite (15-module interactive menu)
python advanced_suite.py

# Pro Suite: run all modules + generate charts, HTML dashboard, CSV exports
python advanced_suite.py --all

# Windows one-click launcher
run_project.bat
```
Open `reports/Netflix_Pro_Dashboard.html` in any browser for the visual dashboard, and `reports/PROJECT_REPORT.md` for the full academic report.

## 8. Data Cleaning (exact specification)
1. Fill missing `country` with `"Unknown"`
2. Fill missing `director` and `cast` with `"Not Listed"`
3. Fill missing `rating` with `"Not Rated"`
4. Drop rows missing `date_added` (10 rows dropped)
5. Extract `year_added` from `date_added` (strip → `pd.to_datetime(errors="coerce")` → `.dt.year`)
6. Verify conversion: 0 parse failures; sample printed
7. Check remaining missing values: all key columns 0
8. **Records remaining: 7,777** (99.87% retained)

Non-destructive derived columns: `date_added_parsed`, `month_added`, `month_name_added`, `primary_country`, `genre_count`, `duration_value`, `duration_unit`. The original raw DataFrame is preserved separately for the Data Quality Audit.

## 9. Required Menu (10 analyses)
1. Count Movies vs TV Shows
2. Number of Titles Added Each Year
3. Top 10 Producing Countries
4. Top 5 Most Common Genres
5. Rating Distribution
6. Oldest and Newest Release Years
7. Search Titles by Keyword
8. Content Added in a Specific Year
9. Total Unique Countries
10. Release Year Summary Statistics (NumPy)
11. Quit (both `0` and `11` exit)

## 10. Pro Analytics Suite (14 additional modules)
Executive KPI Dashboard · Data Quality Audit · Movie vs TV Trend · Genre × Type · Rating × Type · Top Directors & Cast · Duration Analytics · Country Deep-Dive · Monthly Seasonality · 7-Filter Smart Search · Rule-Based Recommender · 6 PNG Charts · HTML Dashboard · Full CSV Exports.

See `PRO_FEATURES_GUIDE.md` for the full module-by-module breakdown. No ML models or IoT hardware are used — everything is transparent Pandas/NumPy analysis.

## 11. Key Results & Insights (all computed from actual execution)
1. **Movies dominate the catalogue, but TV shows are a significant share.** Of 7,777 cleaned titles, **5,377 are Movies (69.14%)** and **2,400 are TV Shows (30.86%)** — roughly seven in ten are films, yet nearly one-third are series.
2. **Additions peaked in 2019.** Yearly additions rose from 2 (2008) to 1,225 (2017), 1,685 (2018), **2,153 (2019)**, 2,009 (2020), then 117 (2021) in this dataset snapshot — showing rapid expansion through 2017–2020.
3. **The U.S. leads production with strong India/UK presence.** Top producers: **United States (3,291)**, **India (990)**, **United Kingdom (722)**, Canada (412), France (349). The catalogue spans **117 unique named countries** (excluding `Unknown`/empty), demonstrating global reach.

Other verified results: oldest 1925, newest 2021; `"love"` → 175 matches; `2019` → 2,153 titles (1,497 Movies, 656 TV Shows); NumPy release year mean 2013.94, median 2017.00, std 8.76, variance 76.74; top rating TV-MA (2,861 / 36.79%).

## 12. Verification Evidence
| File | What it proves |
|---|---|
| `output/sample_run.txt` | Every required option 1–10, invalid menu `99`, empty keyword, not-found keyword, valid year `2019`, out-of-range `1900`, non-numeric `abcd`, and clean exit |
| `output/demo_run.txt` | Non-interactive demo of all 10 core functions |
| `output/pro_suite_run.txt` | All 14 Pro modules, charts, HTML dashboard, and CSV exports executed successfully |
| `notebooks/netflix_analysis.ipynb` | 35 cells, 25 executed code cells, 0 errors (validated with `nbformat`) |
| `output/exports/` | 20+ generated CSV tables (including `cleaned_netflix_titles.csv`) |

## 13. Limitations
- Historical dataset snapshot (up to 2021); not Netflix's live catalogue.
- 506 cleaned records have `country = Unknown`, so country counts are lower bounds.
- Multi-value fields rely on comma splitting.
- Recommender is rule-based overlap scoring (intentionally no ML).

## 14. Future Enhancements
Streamlit/Dash interactive web dashboard, Excel workbook export (`openpyxl`), automated unit tests (`pytest`), additional duration-bucket and cast/director filters.

## 15. Reference
Shivam Bansal, *Netflix Movies and TV Shows*, Kaggle — https://www.kaggle.com/datasets/shivamb/netflix-shows

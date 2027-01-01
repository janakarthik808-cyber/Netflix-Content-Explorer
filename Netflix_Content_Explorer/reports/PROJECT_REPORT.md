# NETFLIX CONTENT EXPLORER — PRO EDITION

## An Interactive, Menu-Driven Python Data Analysis System

### Minor Project Report (Complete Academic Documentation)

---

## 1. Cover Page

| Field | Detail |
|---|---|
| **Project Title** | Netflix Content Explorer – Pro Edition |
| **Domain** | Data Analysis / Python Programming |
| **Language** | Python 3.11 |
| **Libraries** | Pandas, NumPy, Matplotlib, Jupyter |
| **Dataset** | Netflix Movies and TV Shows (`netflix_titles.csv`, Kaggle) |
| **Dataset Size** | 7,787 rows × 12 columns (raw); 7,777 rows (after cleaning) |
| **Deliverables** | Core menu app, Pro Analytics Suite, executed Jupyter Notebook, HTML Dashboard, 6+ Charts, CSV Exports, Verified Sample Runs |
| **Dataset Source** | https://www.kaggle.com/datasets/shivamb/netflix-shows |
| **Date** | December 2026 |

---

## 2. Certificate

*(To be signed by the concerned faculty / project guide as per institutional format.)*

> This is to certify that the minor project titled **"Netflix Content Explorer – Pro Edition"** has been developed and documented using the Netflix Titles dataset with Python, Pandas, NumPy, and Matplotlib. All results presented in this report are computed from actual execution of the program on the dataset.

```
Project Guide: ____________________        Date: ____________
Head of Department: ______________        Date: ____________
```

---

## 3. Declaration

I declare that this project work is my own original work carried out under the guidance of the project guide. The dataset used is a publicly available Kaggle dataset and is properly referenced. All computed outputs, tables, charts, and insights in this report are derived from actual program execution on the dataset; no records or results have been fabricated.

```
Student Name: ____________________        Roll No: ____________
Signature: _______________________        Date: ____________
```

---

## 4. Acknowledgement

I sincerely thank my project guide and faculty members for their guidance and for providing the opportunity to work on this minor project. I acknowledge the Kaggle community and Shivam Bansal for publishing the *Netflix Movies and TV Shows* dataset, and the open-source developers of Python, Pandas, NumPy, Matplotlib, and Jupyter Notebook that made this work possible.

---

## 5. Abstract

Netflix hosts thousands of movies and television shows spanning many countries, genres, ratings, and release years. Manually inspecting such a catalogue to answer questions about content mix, geographic distribution, genre popularity, or growth over time is slow and error-prone. This project presents **Netflix Content Explorer – Pro Edition**, a Python application that loads the Netflix Titles dataset (7,787 records, 12 columns), applies a documented cleaning pipeline (resulting in 7,777 records), and exposes **10 required menu-driven analyses** plus a **14-module Pro Analytics Suite**.

The core application uses **Pandas** for loading, cleaning, grouping, and multi-value parsing; **NumPy** for summary statistics; and **Matplotlib** for visual charts. It features a polished, color-aware console interface with aligned tables, terminal bar charts, input validation, and CSV exports. The Pro Suite adds an executive KPI dashboard, data-quality audit, Movie vs TV trend analysis, Genre × Type and Rating × Type cross-tabulations, top directors and cast members, duration analytics, country deep-dive, monthly seasonality, multi-filter smart search, rule-based content recommendations, six PNG charts, a self-contained HTML dashboard, and CSV exports.

Actual results show that **Movies outnumber TV Shows 5,377 (69.14%) to 2,400 (30.86%)**; additions peaked in **2019 with 2,153 titles**; the **United States (3,291)**, **India (990)**, and **United Kingdom (722)** are the leading producers; and the catalogue covers **117 unique countries**. The system demonstrates a complete, reproducible, beginner-friendly yet advanced data-analysis workflow suitable for academic evaluation.

---

## 6. Table of Contents

1. Cover Page  
2. Certificate  
3. Declaration  
4. Acknowledgement  
5. Abstract  
6. Table of Contents  
7. Introduction  
8. Problem Statement  
9. Project Objectives  
10. Project Scope  
11. Existing System  
12. Proposed System  
13. Dataset Description  
14. Software Requirements  
15. System Architecture  
16. System Workflow  
17. Data Preprocessing  
18. Exploratory Data Analysis  
19. Module Description  
20. Implementation  
21. Important Code Explanations  
22. Testing and Validation  
23. Results and Output Screenshots  
24. Three Key Insights  
25. Advantages  
26. Limitations  
27. Future Enhancements  
28. Conclusion  
29. References  

---

## 7. Introduction

Streaming platforms generate large catalogues whose composition is valuable to understand: how many movies versus series are offered, which countries supply content, which genres and maturity ratings dominate, and how the catalogue has expanded over time. The Netflix Titles dataset captures this information for 7,787 entries across 12 attributes.

**Netflix Content Explorer – Pro Edition** transforms this raw CSV into an interactive analysis system. Rather than a set of disconnected scripts, it is a structured application with reusable functions, a documented cleaning pipeline, robust input handling, visual output, downloadable results, and a separate advanced analytics suite. It satisfies every requirement of the internship specification and extends it with professional-grade features (without adding unrelated ML or IoT components).

---

## 8. Problem Statement

Netflix contains thousands of movies and television shows from different countries, genres, ratings, and release years. Manual analysis of this information is time-consuming and prone to mistakes, especially because:

- Multiple countries and genres are packed into single comma-separated cells.
- Several fields contain missing values (`director`, `cast`, `country`, `rating`, `date_added`).
- `date_added` is stored as text and must be parsed before year-wise analysis.
- Users need interactive exploration (keyword search, year filtering) rather than static one-off calculations.

**Objective of the problem:** develop a Python application that automatically loads, cleans, processes, analyzes, and presents meaningful catalogue information through a menu-driven interface with proper handling of missing data and invalid input.

---

## 9. Project Objectives

1. Load `netflix_titles.csv` using Pandas.
2. Inspect dataset structure (shape, columns, data types, info, missing values).
3. Identify and handle missing values per the specified rules.
4. Clean and prepare data, including extraction of `year_added`.
5. Analyze Movies vs TV Shows.
6. Identify top content-producing countries (handling multi-country cells).
7. Analyze common genres and rating distribution.
8. Search titles by keyword (case-insensitive).
9. Analyze content added in a particular year with validation.
10. Compute NumPy summary statistics for `release_year`.
11. Display results in a clean, user-friendly format.
12. *(Pro)* Provide cross-analysis, dashboards, charts, recommendations, and CSV exports.

---

## 10. Project Scope

**In scope:**
- Netflix movie and TV show catalogue analysis only
- Dataset cleaning and preparation
- Statistical and year-wise, country-wise, genre, and rating analysis
- Interactive title search and year filtering
- Menu-driven execution with both `0` and `11` exit support
- Visual charts, HTML dashboard, CSV exports, Pro analytics modules

**Out of scope (explicitly avoided per specification):**
- Machine-learning models
- IoT hardware or sensor integration
- Web-scale streaming APIs or live Netflix data scraping

---

## 11. Existing System

A typical baseline approach to this dataset is a collection of standalone Python cells or scripts that print fixed counts. Such an approach has limitations:

| Limitation | Impact |
|---|---|
| No unified menu | User cannot choose operations interactively |
| Missing values ignored or dropped silently | Loss of records / incorrect counts |
| Multi-country and multi-genre cells counted as whole strings | Wrong country/genre rankings |
| No input validation | Program crashes on bad year/menu input |
| No visual output or export | Hard to present or reuse results |
| No data-quality reporting | Cleaning decisions not auditable |

---

## 12. Proposed System

The proposed system is a **two-tier modular application**:

- **Tier 1 – Core Application (`netflix_explorer.py`)**: implements the exact required 1–11 menu, all 10 required analysis functions, the specified cleaning pipeline, a styled console UI (`render_table`, `bar_chart`, `banner`), input validation, CSV export of result sets, and three scripted execution modes (`interactive`, `--demo`, `--scripted`).
- **Tier 2 – Pro Analytics Suite (`advanced_suite.py`)**: reuses the cleaning and UI helpers from Tier 1 and adds 14 advanced modules, 6 Matplotlib charts, a self-contained HTML dashboard (`reports/Netflix_Pro_Dashboard.html`), and full CSV exports.

**Key design principles:** reuse via functions, non-destructive cleaning (original `df` preserved separately), ASCII-safe output for Windows consoles, explicit validation, and every reported number traceable to the dataset.

---

## 13. Dataset Description

| Property | Detail |
|---|---|
| Dataset name | Netflix Movies and TV Shows (Netflix Titles Dataset) |
| Source | Kaggle — https://www.kaggle.com/datasets/shivamb/netflix-shows |
| File | `dataset/netflix_titles.csv` |
| Raw size | 7,787 rows × 12 columns |
| Cleaned size | 7,777 rows (10 rows dropped for missing `date_added`) |

### Columns

| # | Column | Type | Meaning |
|---|---|---|---|
| 1 | `show_id` | str | Unique identifier |
| 2 | `type` | str | `Movie` or `TV Show` |
| 3 | `title` | str | Title of the content |
| 4 | `director` | str | Director(s), comma-separated |
| 5 | `cast` | str | Cast members, comma-separated |
| 6 | `country` | str | Country/countries, comma-separated |
| 7 | `date_added` | str | Date added to Netflix (e.g., `August 14, 2020`) |
| 8 | `release_year` | int64 | Original release year |
| 9 | `rating` | str | Maturity rating (`TV-MA`, `PG-13`, etc.) |
| 10 | `duration` | str | `90 min` (Movie) or `4 Seasons` (TV Show) |
| 11 | `listed_in` | str | Genres, comma-separated |
| 12 | `description` | str | Short synopsis |

### Missing values (raw)

| Column | Missing | % |
|---|---:|---:|
| `director` | 2,389 | 30.68% |
| `cast` | 718 | 9.22% |
| `country` | 507 | 6.51% |
| `date_added` | 10 | 0.13% |
| `rating` | 7 | 0.09% |
| All others | 0 | 0.00% |

---

## 14. Software Requirements

### Hardware
- Any PC with 4 GB RAM (8 GB recommended), 500 MB free disk space.

### Software
| Component | Requirement |
|---|---|
| OS | Windows 10/11 (also works on Linux/macOS) |
| Python | 3.10+ (developed on 3.11.9) |
| Pandas | ≥ 1.5 |
| NumPy | ≥ 1.23 |
| Matplotlib | ≥ 3.6 (charts & screenshots) |
| Jupyter | ≥ 1.0 (notebook) |
| Editor | VS Code with Python + Jupyter extensions |

### Installation commands
```powershell
python --version
pip install -r requirements.txt
# or individually:
pip install pandas numpy matplotlib jupyter
```

---

## 15. System Architecture

```
                        +---------------------------+
                        |   dataset/netflix_titles.csv
                        +-------------+-------------+
                                      |
                                      v
                    +-----------------------------------------+
                    |  load_dataset()  ->  raw_df (preserved)  |
                    +--------------------+--------------------+
                                         |
                                         v
     +------------------------------------------------------------------+
     | clean_dataset(df)                                                |
     |  fill country='Unknown'; director/cast='Not Listed';             |
     |  rating='Not Rated'; dropna(date_added); parse date_added;       |
     |  derive year_added, month_added, duration_value, genre_count ... |
     +---------------------------+--------------------------------------+
                                 |
                 +---------------+---------------+
                 |                               |
                 v                               v
+--------------------------------+  +------------------------------------+
| netflix_explorer.py            |  | advanced_suite.py (Pro Suite)      |
| Exact required 1-11 menu       |  | 14 advanced modules + 15-option menu|
| 10 reusable analysis functions |  | Matplotlib charts, HTML dashboard  |
| Styled tables, bar charts,     |  | Smart search, recommender, exports |
| validation, CSV exports        |  | Reuses clean_dataset() & UI helpers|
+----------------+----------------+  +-----------------+------------------+
                 |                                    |
                 +--------------+---------------------+
                                |
                                v
        +----------------------------------------------------+
        | Outputs: terminal, output/analysis_results.txt,     |
        | output/sample_run.txt, output/charts/*.png,          |
        | output/exports/*.csv, reports/Netflix_Pro_Dashboard.html
        +----------------------------------------------------+
```

---

## 16. System Workflow

1. **Start** → load `dataset/netflix_titles.csv` via `pd.read_csv`.
2. **Preserve** raw DataFrame in memory (`raw_df`) for the Data Quality Audit.
3. **Clean** using the exact 6-step pipeline in `clean_dataset()`.
4. **Display** before/after overview (shape, dtypes, missing values, date conversion check).
5. **Choose path**:
   - Core: required menu 1–11 (or `--demo` / `--scripted`).
   - Pro: 15-module Advanced Suite (or `--all`).
6. **Execute** selected function → formatted tables/bar charts + optional CSV export.
7. **Validate** all input (menu choice, keyword, year) with helpful messages.
8. **Return** to menu or exit via `0`/`11` (`15`/`0` in Pro).
9. **Save** `output/analysis_results.txt` on core exit; charts/HTML/exports on Pro run.

---

## 17. Data Preprocessing

Exact required cleaning steps (implemented in `clean_dataset()`):

| Step | Operation | Result |
|---|---|---|
| 1 | `country.fillna("Unknown")` | 0 missing country |
| 2 | `director.fillna("Not Listed")`, `cast.fillna("Not Listed")` | 0 missing director/cast |
| 3 | `rating.fillna("Not Rated")` | 0 missing rating |
| 4 | `dropna(subset=["date_added"])` | 10 rows dropped |
| 5 | `pd.to_datetime(date_added.str.strip(), errors="coerce")` → `dt.year` | `year_added` (int) |
| 6 | Verify conversion | 0 parse failures; sample printed |
| 7 | Post-cleaning missing check | All key columns 0 missing |
| 8 | Record count | **7,777** of 7,787 (99.87% retained) |

**Non-destructive derived columns (added, never replaced):**
`date_added_parsed`, `month_added`, `month_name_added`, `primary_country`, `genre_count`, `duration_value`, `duration_unit`.

**Multi-value handling:** `country`, `listed_in`, `director`, `cast` are split on `,`, exploded, and `.str.strip()`ped. Placeholder values (`Unknown`, `Not Listed`, empty strings) are excluded from country/genre/director/cast rankings so counts remain accurate.

---

## 18. Exploratory Data Analysis

**Before cleaning:** 7,787 records, 12 columns; 11 object/string columns + 1 integer (`release_year`). Missing values concentrated in `director` (30.68%), `cast` (9.22%), `country` (6.51%), `date_added` (0.13%), `rating` (0.09%).

**Basic numerical summary (`release_year`):**

| Statistic | Value |
|---|---:|
| Count | 7,777 |
| Mean | 2013.94 |
| Median | 2017.00 |
| Minimum | 1925 |
| Maximum | 2021 |
| Std Dev | 8.76 |
| Variance | 76.74 |

**Key EDA findings:**
- Two categories: `Movie` (5,377 / 69.14%) and `TV Show` (2,400 / 30.86%).
- `year_added` spans 2008–2021; `release_year` spans 1925–2021.
- Most common rating: `TV-MA` (2,861 / 36.79%).
- 117 unique named countries; 506 records have `country = Unknown`.
- 42 unique genres; average 2.19 genres per title.
- Mean movie duration 99.31 min; median TV series length 1 season.

---

## 19. Module Description

### Core modules — `netflix_explorer.py`

| # | Function | Description |
|---|---|---|
| — | `load_dataset(path)` | Reads CSV; fails safely with message if missing |
| — | `clean_dataset(df)` | Exact 6-step cleaning + derived analytical columns |
| — | `show_dataset_overview(raw, cleaned)` | Before/after shape, dtypes, missing values, date check |
| — | `render_table()`, `bar_chart()`, `banner()`, `export_csv()` | Reusable UI/export utilities |
| 1 | `count_movies_vs_tv_shows(df)` | Counts and percentages + bar chart |
| 2 | `titles_added_each_year(df)` | Chronological yearly counts + peak year + CSV |
| 3 | `top_10_countries(df)` | Splits multi-country cells; top 10 + CSV |
| 4 | `top_5_genres(df)` | Splits `listed_in`; top 5 + CSV |
| 5 | `rating_distribution(df)` | Count and % per rating + CSV |
| 6 | `oldest_and_newest(df)` | Min/max `release_year` + oldest titles |
| 7 | `search_titles_by_keyword(df)` | Case-insensitive title search; no-match handling; CSV |
| 8 | `content_added_in_year(df)` | Validates 4-digit year & range; lists content; CSV |
| 9 | `total_unique_countries(df)` | Unique country count (excl. `Unknown`/empty) + CSV |
| 10 | `release_year_summary_statistics(df)` | NumPy mean/median/min/max/std/var/Q1/Q3 |
| — | `display_menu()`, `run_menu(df)` | Exact 1–11 menu; accepts `0` and `11` to exit |

### Pro modules — `advanced_suite.py`

| # | Function | Description |
|---|---|---|
| 1 | `kpi_dashboard()` | 16 executive KPIs from raw + cleaned data |
| 2 | `data_quality_audit()` | Column-wise missing values before/after + action log + CSV |
| 3 | `movie_tv_trend()` | Yearly pivot of Movies/TV + movie-share shift + CSV |
| 4 | `genre_type_cross()` | Genre × Type crosstab (top 12) + CSV |
| 5 | `rating_type_cross()` | Rating × Type crosstab + top rating per type + CSV |
| 6 | `top_people()` | Top 10 directors & cast members + CSVs |
| 7 | `duration_analytics()` | Movie minutes / TV seasons stats + longest titles |
| 8 | `country_deep_dive()` | Interactive country profile + top genres/ratings + CSV |
| 9 | `seasonality()` | Monthly additions + bar chart + CSV |
| 10 | `smart_search()` | 7-filter combined search + CSV |
| 11 | `recommender()` | Rule-based similarity scoring + CSV |
| 12 | `generate_charts()` | 6 styled PNG charts |
| 13 | `generate_html_report()` | Self-contained HTML dashboard with embedded charts |
| 14 | `export_all()` | Cleaned dataset + 5 summary CSVs |

---

## 20. Implementation

### Files and locations

```
Netflix_Content_Explorer/
    dataset/netflix_titles.csv
    netflix_explorer.py                     # Core app (exact 1-11 menu)
    advanced_suite.py                       # Pro Analytics Suite
    run_project.bat                         # Windows launcher
    requirements.txt
    notebooks/netflix_analysis.ipynb        # Executed notebook (35 cells, 0 errors)
    output/
        analysis_results.txt                # Core summary + 3 insights
        sample_run.txt                      # Scripted run: all 10 options + invalid cases
        demo_run.txt                        # Core demo run
        pro_suite_run.txt                    # Full Pro Suite run
        charts/  (7 PNGs)
        screenshots/ (4 terminal screenshots)
        exports/ (20+ CSVs)
    reports/
        PROJECT_REPORT.md                   # This report
        Netflix_Pro_Dashboard.html          # Interactive HTML dashboard
    README.md
    PRO_FEATURES_GUIDE.md
    STEP_BY_STEP_VS_CODE_GUIDE.md
```

### Exact commands to run

```powershell
pip install -r requirements.txt

python netflix_explorer.py             # interactive required menu
python netflix_explorer.py --scripted  # auto-test every menu option + invalid inputs
python netflix_explorer.py --demo      # non-interactive core demo

python advanced_suite.py               # interactive 15-module Pro menu
python advanced_suite.py --all         # all Pro modules + charts + HTML + exports

run_project.bat                        # Windows launcher menu
```

---

## 21. Important Code Explanations

### 21.1 Exact cleaning pipeline
```python
cleaned["country"]  = cleaned["country"].fillna("Unknown")
cleaned["director"] = cleaned["director"].fillna("Not Listed")
cleaned["cast"]     = cleaned["cast"].fillna("Not Listed")
cleaned["rating"]   = cleaned["rating"].fillna("Not Rated")
before_drop = len(cleaned)
cleaned = cleaned.dropna(subset=["date_added"]).copy()
cleaned["date_added"] = cleaned["date_added"].astype(str).str.strip()
cleaned["date_added_parsed"] = pd.to_datetime(cleaned["date_added"], errors="coerce")
cleaned["year_added"] = cleaned["date_added_parsed"].dt.year.astype(int)
```
`errors="coerce"` converts unparseable dates to `NaT` instead of crashing; `.str.strip()` removes leading spaces present in some CSV rows. The original `df` is untouched because `clean_dataset()` works on `df.copy()`.

### 21.2 Splitting multi-country cells correctly
```python
countries = df["country"].dropna().astype(str).str.split(",").explode().str.strip()
countries = countries[(countries != "Unknown") & (countries != "")]
top10 = countries.value_counts().head(10)
```
`str.split(",")` turns `"United States, Canada"` into a list; `explode()` creates one row per country; `str.strip()` normalizes whitespace; placeholders/empty strings are excluded. The same pattern is used for genres, directors, and cast.

### 21.3 NumPy summary statistics
```python
years = df["release_year"].dropna().to_numpy(dtype=float)
print(f"Mean: {np.mean(years):.2f}")
print(f"Median: {np.median(years):.2f}")
print(f"Standard Deviation: {np.std(years):.2f}")
print(f"Variance: {np.var(years):.2f}")
```
`dropna()` and `to_numpy(dtype=float)` guarantee valid numeric input; f-strings format readable output.

### 21.4 Exit compatibility (0 and 11)
```python
elif choice in ("11", "0", "q", "Q", "quit", "exit"):
    break
```
Resolves the specification's inconsistency where the menu lists `11. Quit` while the Inputs section mentions `0` as exit.

### 21.5 Rule-based recommender (no ML)
```python
s = len(genre_overlap) * 2       # shared genres weighted double
if country_overlap: s += 2       # same production country
if same_type: s += 1             # same Movie/TV Show format
if abs(release_diff) <= 3: s += 1
```
Transparent scoring; example: for `"Stranger Things"`, top recommendations include *Chilling Adventures of Sabrina*, *The Umbrella Academy*, and *Warrior Nun* (score 8).

---

## 22. Testing and Validation

All 10 required operations plus invalid cases were executed against the real dataset. Evidence: `output/sample_run.txt` (scripted run), `output/demo_run.txt`, `output/pro_suite_run.txt`, and `output/analysis_results.txt`.

| # | Test Case | Input | Expected / Actual Result | Status |
|---|---|---|---|---|
| 1 | Movie & TV counts | Option 1 | Movies 5,377 (69.14%); TV Shows 2,400 (30.86%) | PASS |
| 2 | Year-wise additions | Option 2 | 2008: 2 … 2019: 2,153 (peak) … 2021: 117; total 7,777 | PASS |
| 3 | Top 10 countries | Option 3 | US 3,291; India 990; UK 722; Canada 412; … Mexico 154 | PASS |
| 4 | Top 5 genres | Option 4 | International Movies 2,437; Dramas 2,106; Comedies 1,471; International TV Shows 1,198; Documentaries 786 | PASS |
| 5 | Rating distribution | Option 5 | TV-MA 2,861 (36.79%), TV-14 1,928 (24.79%), … total 7,777 | PASS |
| 6 | Oldest / newest year | Option 6 | 1925 (*Pioneers: First Women Filmmakers\**) and 2021 (31 titles) | PASS |
| 7 | Valid keyword search | Option 7, `"love"` | 175 matching titles | PASS |
| 8 | Invalid keyword search | Option 7, `"zzzzzznotfound"` | "[X] No titles found" + suggestion | PASS |
| 9 | Valid year | Option 8, `2019` | 2,153 titles (1,497 Movies, 656 TV Shows) | PASS |
| 10 | Out-of-range year | Option 8, `1900` | "[X] No data available for 1900. Valid range: 2008–2021" | PASS |
| 11 | Non-numeric year | Option 8, `abcd` | "[X] Invalid input. Please enter a 4-digit numeric year" | PASS |
| 12 | Unique countries | Option 9 | 117 unique countries; 506 `Unknown` | PASS |
| 13 | NumPy statistics | Option 10 | Mean 2013.94, Median 2017.00, Min 1925, Max 2021, Std 8.76, Var 76.74 | PASS |
| 14 | Invalid menu choice | `99` | "[X] Invalid choice: '99'. Please enter 1–11" | PASS |
| 15 | Exit via `0` | `0` | Goodbye message; clean exit (code 0) | PASS |
| 16 | Exit via `11` | `11` | Supported in `run_menu()` exit branch | PASS |
| 17 | Pro Suite all modules | `python advanced_suite.py --all` | 14 modules + 6 charts + HTML + CSVs (exit 0) | PASS |
| 18 | Notebook execution | `jupyter nbconvert --execute` | 35 cells, 25 code cells executed, 0 errors | PASS |

**Cross-validation:** the yearly counts sum to 7,777; Movie + TV Show counts sum to 7,777; every rating percentage sums to 100.00%; `raw 7,787 - 10 dropped = 7,777`. Core and Pro both report 117 unique countries after excluding `Unknown` and empty placeholders.

---

## 23. Results and Output Screenshots

### 23.1 Required analysis results (actual numbers)

**Movies vs TV Shows**

| Category | Count | Percentage |
|---|---:|---:|
| Movies | 5,377 | 69.14% |
| TV Shows | 2,400 | 30.86% |
| **Total** | **7,777** | **100.00%** |

**Titles Added Each Year**

| Year | 2008 | 2009 | 2010 | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Titles | 2 | 2 | 1 | 13 | 3 | 11 | 25 | 88 | 443 | 1,225 | 1,685 | **2,153** | 2,009 | 117 |

**Top 10 Producing Countries**

| Rank | Country | Titles | Rank | Country | Titles |
|---:|---|---:|---:|---|---:|
| 1 | United States | 3,291 | 6 | Japan | 286 |
| 2 | India | 990 | 7 | Spain | 215 |
| 3 | United Kingdom | 722 | 8 | South Korea | 212 |
| 4 | Canada | 412 | 9 | Germany | 199 |
| 5 | France | 349 | 10 | Mexico | 154 |

**Top 5 Genres**

| Rank | Genre | Count |
|---:|---|---:|
| 1 | International Movies | 2,437 |
| 2 | Dramas | 2,106 |
| 3 | Comedies | 1,471 |
| 4 | International TV Shows | 1,198 |
| 5 | Documentaries | 786 |

**Rating Distribution (top 6 of 15)**

| Rating | Count | Share |
|---|---:|---:|
| TV-MA | 2,861 | 36.79% |
| TV-14 | 1,928 | 24.79% |
| TV-PG | 804 | 10.34% |
| R | 665 | 8.55% |
| PG-13 | 386 | 4.96% |
| TV-Y | 279 | 3.59% |

**Release-Year Summary (NumPy):** Mean 2013.94 | Median 2017.00 | Min 1925 | Max 2021 | Std Dev 8.76 | Variance 76.74.

### 23.2 Terminal screenshots (rendered from actual captured runs)

![Startup and Menu](output/screenshots/01_startup_menu.png)

*Figure 1: Startup banner, dataset overview, missing-value audit, date conversion check, and required 1–11 menu (`output/sample_run.txt`).*

![Analysis Output](output/screenshots/02_analysis_output.png)

*Figure 2: Options 1 and 2 — Movies vs TV Shows and chronological yearly additions with terminal bar charts.*

![Countries and Genres](output/screenshots/03_countries_genres.png)

*Figure 3: Options 3 and 4 — Top 10 Countries and Top 5 Genres with aligned tables and bar charts.*

![Pro Suite](output/screenshots/04_pro_suite.png)

*Figure 4: Pro Suite Executive KPI Dashboard and Data Quality Audit (`output/pro_suite_run.txt`).*

### 23.3 Visual charts (generated by Matplotlib from the cleaned dataset)

![Movies vs TV](output/charts/01_movies_vs_tv.png)

*Figure 5: Movies vs TV Shows (`output/charts/01_movies_vs_tv.png`)*

![Yearly Additions](output/charts/02_titles_added_per_year.png)

*Figure 6: Titles Added Each Year (`output/charts/02_titles_added_per_year.png`)*

![Top Countries](output/charts/03_top_10_countries.png)

*Figure 7: Top 10 Producing Countries (`output/charts/03_top_10_countries.png`)*

![Top Genres](output/charts/04_top_10_genres.png)

*Figure 8: Top 10 Genres (`output/charts/04_top_10_genres.png`)*

![Ratings](output/charts/05_rating_distribution.png)

*Figure 9: Rating Distribution (`output/charts/05_rating_distribution.png`)*

![Movie vs TV Trend](output/charts/06_movie_tv_trend.png)

*Figure 10: Movie vs TV Additions by Year (`output/charts/06_movie_tv_trend.png`)*

> An interactive HTML dashboard combining all charts, KPI cards, ranked tables, and insights is available at `reports/Netflix_Pro_Dashboard.html` (open in any browser).

---

## 24. Three Key Insights

1. **Movies dominate the catalogue, but TV shows are a substantial and growing strategic share.**  
   Of the 7,777 cleaned titles, **5,377 are Movies (69.14%)** and **2,400 are TV Shows (30.86%)**. In simple terms, roughly seven out of every ten titles are films, yet nearly one-third are series — Netflix is not purely a movie library, and its series segment represents a major portion of viewing choice. The Pro trend analysis also shows the movie share shifting over time as original series expanded.

2. **Content additions grew dramatically and peaked in 2019, followed by a sharp 2021 drop in this snapshot.**  
   Yearly additions rose from just **2 titles in 2008** to **1,225 in 2017**, **1,685 in 2018**, and a peak of **2,153 in 2019**, with **2,009 in 2020** and **117 in 2021**. This tells us Netflix went through an intense catalogue-expansion phase around 2017–2020. The 2021 figure reflects the dataset's coverage cutoff (this Kaggle snapshot ends in 2021) rather than a claim about Netflix's current catalogue.

3. **The United States leads production by a wide margin, while India and the UK confirm global content strategy.**  
   Top producers are **United States (3,291)**, **India (990)**, and **United Kingdom (722)**, followed by Canada (412) and France (349). The United States alone accounts for 42.3% of the cleaned catalogue (counting co-productions), while India's strong second place highlights Netflix's investment in Indian originals. Across **117 unique named countries** (excluding Unknown), the platform's catalogue is genuinely international, not just American.

**How the application helps:** Instead of manually counting rows, a user can launch one program, pick any of the 10 required analyses (or 14 Pro modules), verify cleaning quality, search titles, filter by year or country, export results to CSV, and view visual charts/dashboard — all reproducible from the included dataset and scripts.

---

## 25. Advantages

- **Complete & reproducible:** one dataset, one cleaning pipeline, verified actual results.
- **Robust input handling:** invalid menus, empty keywords, non-numeric and out-of-range years are handled gracefully.
- **Exact spec compliance:** required menu, both `0` and `11` exit, exact cleaning rules, NumPy stats.
- **Modular & reusable:** 10 core functions + 14 Pro modules with shared utilities.
- **Accurate multi-value parsing:** multi-country/genre/director/cast cells split properly; placeholders excluded.
- **Professional UI/UX:** styled banners, aligned tables, terminal bar charts, color support when available, ASCII-safe fallback on Windows.
- **Visual + exportable output:** 7 PNG charts, HTML dashboard, 20+ CSV exports, executed notebook.
- **Beginner-friendly yet advanced:** clear comments and documentation, without ML/IoT scope creep.

---

## 26. Limitations

- The dataset is a historical snapshot (up to 2021) and does not represent Netflix's current live catalogue.
- 506 cleaned records have `country = Unknown`, so country-based counts are lower bounds.
- Multi-value fields are split by comma; entries containing commas inside names would need more advanced parsing.
- Recommender is rule-based overlap scoring, not a trained personalization model (intentionally, to stay within scope).
- Charts are static PNGs; the HTML dashboard is self-contained rather than a live web application.

---

## 27. Future Enhancements

- Add interactive web dashboard using Streamlit or Dash (same cleaning/analysis core).
- Include time-series forecasting of additions (clearly separated from core scope).
- Add more filters (duration buckets, cast/director lookup) and pivot builder UI.
- Add unit tests (`pytest`) for cleaning and each analysis function.
- Support automatic refresh when a newer Kaggle dataset version is placed in `dataset/`.
- Export Excel workbooks with multiple formatted sheets (requires `openpyxl`).

---

## 28. Conclusion

Netflix Content Explorer – Pro Edition successfully converts the raw Netflix Titles dataset into an interactive, reliable, and visually rich analysis system. The project satisfies all 12 phases of the internship specification: environment setup, folder structure, library imports, dataset loading, EDA, exact data cleaning, 10 reusable analysis functions, the required 1–11 menu (with both `0` and `11` exit support), formatted output, comprehensive testing, result analysis with three genuine insights, and complete documentation.

The Pro Edition further distinguishes the submission with 14 advanced analytical modules, seven charts, a styled HTML dashboard, CSV exports, an executed Jupyter notebook with zero errors, and verified scripted runs demonstrating every menu option and all invalid-input cases. Every number in this report was produced by executing the included code on the included dataset.

---

## 29. References

1. Bansal, Shivam. *Netflix Movies and TV Shows* (Netflix Titles Dataset), Kaggle.  
   https://www.kaggle.com/datasets/shivamb/netflix-shows
2. Pandas Documentation — https://pandas.pydata.org/docs/
3. NumPy Documentation — https://numpy.org/doc/
4. Matplotlib Documentation — https://matplotlib.org/stable/
5. Jupyter Notebook Documentation — https://docs.jupyter.org/
6. Python 3 Documentation — https://docs.python.org/3/
7. Visual Studio Code — Python Tutorial — https://code.visualstudio.com/docs/python/python-tutorial

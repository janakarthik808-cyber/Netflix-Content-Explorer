# Pro Edition -- Advanced Features Guide

This project goes well beyond the basic internship version. The **required 1–11 menu** is preserved exactly in `netflix_explorer.py`, and a separate **15-module Pro Analytics Suite** (`advanced_suite.py`) plus a visual dashboard and exports make the submission stand out.

## What makes this Pro Edition different

| Basic version (typical submission) | This Pro Edition |
|---|---|
| Plain text counts | Aligned tables, ASCII bar charts, styled banners, color-aware CLI |
| Single script | Modular architecture (`netflix_explorer.py` + `advanced_suite.py`) |
| Only 10 functions | 10 required functions **+ 14 advanced analytical modules** |
| No visual output | 6 high-resolution PNG charts + notebook chart |
| No dashboard | Self-contained HTML dashboard with KPI cards, charts, tables, insights |
| No exports | 20+ CSV exports (cleaned data, audit, crosstabs, filtered results) |
| Basic search | Multi-filter smart search + rule-based content recommender |
| No cross analysis | Genre x Type, Rating x Type, Movie vs TV year trend, seasonality |
| No duration handling | Parsed movie minutes / TV seasons with statistics & extremes |
| No validation evidence | Scripted run of every menu option + invalid inputs + both exit keys |

## Architecture

```
Netflix_Content_Explorer/
  dataset/netflix_titles.csv              Real dataset (7,787 rows x 12 columns)
  netflix_explorer.py                     Core app: exact required 1-11 menu, cleaning, UI
  advanced_suite.py                       Pro Suite: 14 advanced modules, charts, HTML
  run_project.bat                         Windows one-click launcher
  requirements.txt                        Exact dependency list
  notebooks/netflix_analysis.ipynb        Executed Jupyter notebook (core + Pro cells)
  output/
    analysis_results.txt                  Core results summary + 3 insights
    sample_run.txt                        Complete scripted run: all 10 options + invalid inputs
    demo_run.txt                          Non-interactive demo of every core option
    pro_suite_run.txt                      Full Pro Suite run transcript
    charts/*.png                           6 Matplotlib charts (+ notebook_overview.png)
    exports/*.csv                          20+ exported tables (cleaned data, reports, filters)
  reports/
    Netflix_Pro_Dashboard.html            Self-contained styled HTML dashboard
    PROJECT_REPORT.md                     29-section academic project report
  README.md
  PRO_FEATURES_GUIDE.md
  STEP_BY_STEP_VS_CODE_GUIDE.md
```

## Pro Suite modules (15-option interactive menu)

1. **Executive KPI Dashboard** – 16 headline metrics computed from raw and cleaned data
2. **Data Quality Audit** – column-by-column missing values before/after + cleaning action log + CSV
3. **Movie vs TV Trend by Year Added** – pivot table, movie-share shift, CSV
4. **Genre x Type Cross-Analysis** – which genres skew to movies vs shows, CSV
5. **Rating x Type Cross-Analysis** – rating categories split by content type, CSV
6. **Top Directors & Cast Members** – correctly splits multi-person cells, excludes placeholders, CSV
7. **Duration Analytics** – mean/median/std/min/max for movie minutes and TV seasons, longest titles
8. **Country Deep-Dive Explorer** – pick any country → full profile, top genres/ratings, CSV
9. **Monthly Addition Seasonality** – which months Netflix adds most titles, bar chart, CSV
10. **Multi-Filter Smart Search** – combine keyword (title+description), type, country, genre, rating, year range → CSV
11. **Content Recommender** – rule-based similarity score (shared genres ×2, country +2, type +1, release proximity +1), CSV
12. **Generate Visual Charts** – 6 PNG charts in `output/charts/`
13. **Generate HTML Dashboard Report** – `reports/Netflix_Pro_Dashboard.html` with embedded charts
14. **Export Cleaned Data & Summary Tables** – cleaned dataset + 5 summary CSVs
15. **Quit**

> No machine-learning models or hardware/IoT are used; all advanced modules are transparent Pandas/NumPy data analysis.

## Commands

```powershell
pip install -r requirements.txt

python netflix_explorer.py             # exact required 1-11 menu (interactive)
python netflix_explorer.py --scripted  # auto-run every core option + invalid inputs
python netflix_explorer.py --demo      # quick non-interactive core demo

python advanced_suite.py               # interactive 15-module Pro menu
python advanced_suite.py --all         # run all Pro modules + charts + HTML + exports

run_project.bat                        # Windows launcher menu
```

## Verification evidence included
- `output/sample_run.txt` proves every required menu option executes, including: valid keyword `"love"`, invalid keyword `"zzzzzznotfound"`, valid year `2019`, out-of-range `1900`, non-numeric `abcd`, invalid menu `99`, and exit via `0` (exit `11` also supported in code).
- `output/pro_suite_run.txt` proves all 14 Pro modules execute on the real dataset with actual numbers.
- `reports/Netflix_Pro_Dashboard.html` opens in any browser with embedded PNG charts (base64) and real computed values.

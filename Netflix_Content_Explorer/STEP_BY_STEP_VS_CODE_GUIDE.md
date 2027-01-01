# Step-by-Step Guide: Run "Netflix Content Explorer — Pro Edition" in VS Code

This guide takes you from zero to a complete working run of **both** the required core application and the Pro Analytics Suite in VS Code (Windows). Every command matches the actual files in this folder.

---

## PHASE 1 — Environment Setup

### 1.1 Install Python
1. Go to https://www.python.org/downloads/
2. Download **Python 3.10+** (3.11 works great).
3. Run the installer and **check "Add Python to PATH"**.
4. Click "Install Now".

**Verify (PowerShell):**
```powershell
python --version
pip --version
```
Expected: Python version (e.g. `Python 3.11.9`) and pip version.

### 1.2 Install VS Code & extensions
1. Download from https://code.visualstudio.com/ and install.
2. Open VS Code → Extensions (`Ctrl+Shift+X`):
   - **Python** (Microsoft)
   - **Jupyter** (Microsoft)

### 1.3 Install required libraries
Open a terminal in VS Code (``Ctrl+` ``) and run:
```powershell
pip install -r requirements.txt
```
(or `pip install pandas numpy matplotlib jupyter`)

**Verify:**
```powershell
python -c "import pandas, numpy, matplotlib; print('pandas', pandas.__version__, '| numpy', numpy.__version__, '| matplotlib', matplotlib.__version__)"
```

### 1.4 Dataset
Included at `Netflix_Content_Explorer/dataset/netflix_titles.csv` (real Netflix dataset, 7,787 rows × 12 columns). To use your own Kaggle copy: download from https://www.kaggle.com/datasets/shivamb/netflix-shows and replace this file.

**Verify dataset is readable:**
```powershell
cd "C:\Users\janak\OneDrive\Documents\Default Project\Netflix_Content_Explorer"
python -c "import pandas as pd; df=pd.read_csv('dataset/netflix_titles.csv'); print(df.shape); print(df.columns.tolist())"
```
Expected: `(7787, 12)` and the 12 column names.

---

## PHASE 2 — Open the Project in VS Code

1. **File → Open Folder…** → select `Netflix_Content_Explorer`.
2. Your Explorer should show:
   ```
   Netflix_Content_Explorer/
       dataset/netflix_titles.csv
       notebooks/netflix_analysis.ipynb
       output/
           analysis_results.txt
           sample_run.txt, demo_run.txt, pro_suite_run.txt
           charts/       (7 PNG charts)
           screenshots/  (4 terminal screenshots)
           exports/      (20+ CSV exports)
       reports/
           PROJECT_REPORT.md
           Netflix_Pro_Dashboard.html
       netflix_explorer.py
       advanced_suite.py
       run_project.bat
       requirements.txt
       README.md
       PRO_FEATURES_GUIDE.md
       STEP_BY_STEP_VS_CODE_GUIDE.md
   ```

**Why this structure?** `dataset/` keeps raw data separate; `notebooks/` holds the executed Jupyter notebook; `output/` stores results, charts, screenshots and exports; `reports/` holds the academic report and HTML dashboard; the two `.py` files separate the exact required core menu from the advanced suite.

---

## PHASE 3 — Run the Core Application (Required 1–11 Menu)

This is the main deliverable specified by your project requirements.

1. **Terminal → New Terminal** (``Ctrl+` ``).
2. Make sure you are in the project folder:
   ```powershell
   cd "C:\Users\janak\OneDrive\Documents\Default Project\Netflix_Content_Explorer"
   ```
   (Adjust the path to where you extracted the ZIP.)
3. Run:
   ```powershell
   python netflix_explorer.py
   ```

### What happens
- Loads the dataset and prints a styled startup banner + before/after cleaning overview (missing values, dtypes, `date_added` → `year_added` verification).
- Shows the exact required menu:

```
========== NETFLIX CONTENT EXPLORER ==========

1. Count Movies vs TV Shows
2. Number of Titles Added Each Year
3. Top 10 Producing Countries
4. Top 5 Most Common Genres
5. Rating Distribution
6. Oldest and Newest Release Years
7. Search Titles by Keyword
8. Content Added in a Specific Year
9. Total Unique Countries
10. Release Year Summary Statistics
11. Quit

==============================================
Enter your choice (0 or 11 to quit):
```

4. Type `1`–`10` to run an analysis. Results appear as aligned tables + ASCII bar charts; many options also export a CSV to `output/exports/`. Press Enter to return to the menu.
5. Type `11` **or** `0` to quit. `output/analysis_results.txt` is saved automatically.

### Sample inputs to test validation
- Option **7**: `love` (175 matches) and `zzzzzznotfound` (no-match message)
- Option **8**: `2019` (valid), `1900` (out of range), `abcd` (non-numeric)
- Menu choice `99` (invalid choice message, no crash)

---

## PHASE 4 — Run the Core Demo / Scripted Verification

```powershell
python netflix_explorer.py --scripted
```
Automatically runs **every** menu option 1–10 plus all the invalid input cases above and exits via `0` — reproducing `output/sample_run.txt`.

```powershell
python netflix_explorer.py --demo
```
Quick non-interactive demo of every core analysis.

To capture your own run for submission:
```powershell
python netflix_explorer.py --scripted > output\my_sample_run.txt 2>&1
```

---

## PHASE 5 — Run the Pro Analytics Suite (the "wow" factor)

```powershell
python advanced_suite.py
```
A 15-option menu adds:
1. Executive KPI Dashboard · 2. Data Quality Audit · 3. Movie vs TV Trend · 4. Genre × Type · 5. Rating × Type · 6. Top Directors & Cast · 7. Duration Analytics · 8. Country Deep-Dive · 9. Monthly Seasonality · 10. Multi-Filter Smart Search · 11. Content Recommender · 12. Generate 6 PNG Charts · 13. Generate HTML Dashboard · 14. Export Cleaned Data & Summary Tables · 15. Quit (`0` also exits).

To generate **everything** in one command (charts + dashboard + all CSV exports + full transcript):
```powershell
python advanced_suite.py --all
```
This produces:
- `output/charts/*.png` — 6 styled Matplotlib charts
- `reports/Netflix_Pro_Dashboard.html` — open it in a browser (or right-click → Open with Live Server)
- `output/exports/*.csv` — 20+ exported tables including `cleaned_netflix_titles.csv`
- `output/pro_suite_run.txt` — complete execution transcript when redirected

Alternatively, double-click **`run_project.bat`** for a simple Windows launcher menu (core app / Pro suite / full demo / open dashboard).

---

## PHASE 6 — Run the Jupyter Notebook

1. In VS Code, open `notebooks/netflix_analysis.ipynb`.
2. Select a Python kernel (top-right "Select Kernel") — choose your Python installation.
3. Click **Run All** (or run cells with `Shift+Enter`).

The notebook has 35 cells covering: imports, loading, EDA, exact cleaning, all 10 required functions, interactive menu cell, three key insights, and Pro cells (derived columns, KPIs, pivot trend, crosstabs, charts). It has been executed with **0 errors**.

> The notebook uses relative paths (`../dataset/netflix_titles.csv` inside `notebooks/`), which is VS Code/Jupyter's working directory when you open the notebook.

---

## PHASE 7 — What Each Core Analysis Does

| Menu | Function | What it shows |
|---|---|---|
| 1 | `count_movies_vs_tv_shows` | Counts and % of Movies vs TV Shows + bar chart |
| 2 | `titles_added_each_year` | Year-wise additions (chronological) + peak year + CSV |
| 3 | `top_10_countries` | Top 10 countries (multi-country cells split) + CSV |
| 4 | `top_5_genres` | Top 5 genres (`listed_in` split) + CSV |
| 5 | `rating_distribution` | Count and % per rating + CSV |
| 6 | `oldest_and_newest` | Oldest/newest `release_year` + oldest titles |
| 7 | `search_titles_by_keyword` | Case-insensitive title search + CSV |
| 8 | `content_added_in_year` | Titles added in a given `year_added` + CSV |
| 9 | `total_unique_countries` | Unique named countries excluding `Unknown`/empty + CSV |
| 10 | `release_year_summary_statistics` | NumPy mean/median/min/max/std/var/Q1/Q3 |

---

## PHASE 8 — Verification Checklist (before submission)

- [ ] `python --version` → Python 3.x; `pip install -r requirements.txt` succeeded
- [ ] `dataset/netflix_titles.csv` exists and loads with shape `(7787, 12)`
- [ ] `python netflix_explorer.py` shows the styled banner + exact 1–11 menu
- [ ] Option 1 → Movies 5,377 (69.14%), TV Shows 2,400 (30.86%)
- [ ] Option 2 → 2008: 2 … 2019: 2,153 (peak) … 2021: 117
- [ ] Option 3 → United States 3,291, India 990, UK 722 (top 3)
- [ ] Option 4 → International Movies 2,437, Dramas 2,106, Comedies 1,471
- [ ] Option 5 → TV-MA 2,861 (36.79%) is #1; percentages sum to 100%
- [ ] Option 6 → oldest 1925, newest 2021
- [ ] Option 7 → `love` gives 175; `zzzzzznotfound` shows no-match message
- [ ] Option 8 → `2019` gives 2,153; `1900` and `abcd` are rejected gracefully
- [ ] Option 9 → **117** unique countries; 506 `Unknown`
- [ ] Option 10 → mean 2013.94, median 2017.00, min 1925, max 2021, std 8.76
- [ ] Invalid menu choice `99` shows an error (no crash)
- [ ] Both `0` and `11` exit cleanly
- [ ] `output/analysis_results.txt` is generated on exit
- [ ] `python advanced_suite.py --all` generates charts, HTML dashboard, and exports
- [ ] Notebook runs with 0 errors

---

## PHASE 9 — Common Issues & Fixes

**"Dataset not found"** → Run commands from inside `Netflix_Content_Explorer`; confirm `dataset/netflix_titles.csv` exists.

**"ModuleNotFoundError: No module named pandas/numpy/matplotlib"** → `pip install -r requirements.txt`. In VS Code, make sure the selected interpreter is the same Python pip installed to (`Ctrl+Shift+P` → "Python: Select Interpreter").

**Notebook can't find CSV** → Open the notebook from VS Code (working dir = `notebooks/`). If running from the project root, change the path to `dataset/netflix_titles.csv`.

**Garbled box characters in terminal** → The app automatically uses ASCII-safe characters on non-UTF-8 Windows consoles. For the best look, use Windows Terminal / VS Code integrated terminal.

**PowerShell blocks scripts** → No scripts are required; run the `python ...` commands directly, or double-click `run_project.bat`.

---

## What to Submit

Your ZIP already contains everything required and more:
1. `notebooks/netflix_analysis.ipynb` (executed Jupyter Notebook)
2. `netflix_explorer.py` + `advanced_suite.py` (well-commented Python code)
3. `output/sample_run.txt` (every required menu option + invalid cases), `output/pro_suite_run.txt`, `output/analysis_results.txt`
4. `reports/PROJECT_REPORT.md` (complete 29-section report with screenshots & 3 insights)
5. `reports/Netflix_Pro_Dashboard.html` + `output/charts/*.png` + `output/exports/*.csv`
6. `README.md`, `PRO_FEATURES_GUIDE.md`, and this guide

Open `reports/Netflix_Pro_Dashboard.html` during your viva/demo — it is the fastest way to show the project is beyond a basic submission. Good luck!

"""
===============================================================================
 NETFLIX CONTENT EXPLORER  --  PRO EDITION (Core Application)
 An Interactive, Menu-Driven Python Data Analysis System
===============================================================================
 Required menu (1-10 analyses, 11 Quit) is preserved exactly as specified,
 with upgraded UI/UX: styled banners, aligned tables, terminal bar charts,
 pagination, input validation, and CSV export of result sets.

 Companion module: advanced_suite.py (Pro analytics, charts, HTML dashboard)
 Run:
     python netflix_explorer.py              # interactive required menu
     python netflix_explorer.py --demo       # full non-interactive demo
     python netflix_explorer.py --scripted   # scripted run of every menu option
"""

import os
import sys
import csv
import pandas as pd
import numpy as np

# Windows consoles often default to cp1252, which cannot print some titles.
# Use ASCII-safe output when the terminal is not UTF-8 so the app never crashes.
if hasattr(sys.stdout, "reconfigure") and not (sys.stdout.encoding or "").lower().startswith("utf"):
    sys.stdout.reconfigure(encoding="ascii", errors="backslashreplace")

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
DATASET_PATH = os.path.join("dataset", "netflix_titles.csv")
OUTPUT_DIR = "output"
EXPORT_DIR = os.path.join("output", "exports")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "analysis_results.txt")

# ANSI colors (automatically disabled when stdout is redirected / on legacy shells)
USE_COLOR = hasattr(sys.stdout, "isatty") and sys.stdout.isatty() and os.name != "nt" or (
    hasattr(sys.stdout, "isatty") and sys.stdout.isatty() and os.environ.get("WT_SESSION") is not None
)
C = {
    "reset": "\033[0m", "bold": "\033[1m", "dim": "\033[2m",
    "cyan": "\033[36m", "blue": "\033[34m", "green": "\033[32m",
    "yellow": "\033[33m", "red": "\033[31m", "magenta": "\033[35m",
}


def col(name, text):
    return f"{C[name]}{text}{C['reset']}" if USE_COLOR else text


# ---------------------------------------------------------------------------
# UI helpers
# ---------------------------------------------------------------------------
def banner(title="NETFLIX CONTENT EXPLORER", subtitle="Interactive Data Analysis System  |  Pro Edition"):
    w = 74
    print("\n" + col("cyan", "#" + "=" * (w - 2) + "#"))
    print(col("cyan", "|") + col("bold", f"{title:^{w - 2}}") + col("cyan", "|"))
    print(col("cyan", "|") + col("dim", f"{subtitle:^{w - 2}}") + col("cyan", "|"))
    print(col("cyan", "#" + "=" * (w - 2) + "#"))


def print_header(title: str) -> None:
    line = "=" * 72
    print("\n" + col("cyan", line))
    print(col("bold", " " + title))
    print(col("cyan", line))


def print_sub(title: str) -> None:
    print(col("yellow", "\n> " + title))


def render_table(headers, rows, aligns=None, max_widths=None):
    """Print a clean aligned table with header separators."""
    headers = [str(h) for h in headers]
    rows = [[str(x) for x in r] for r in rows]
    n = len(headers)
    aligns = aligns or ["<"] * n
    max_widths = max_widths or [60] * n

    def clip(s, w):
        return s if len(s) <= w else s[:w - 3] + "..."

    cells = [[clip(v, max_widths[j]) for j, v in enumerate(row)] for row in rows]
    widths = [max([len(headers[j])] + [len(r[j]) for r in cells]) for j in range(n)]
    sep = "+".join("-" * (widths[j] + 2) for j in range(n))
    top = "+".join("-" * (widths[j] + 2) for j in range(n))
    bot = "+".join("-" * (widths[j] + 2) for j in range(n))

    def fmt(row):
        return "| " + " | ".join(
            format(row[j], aligns[j] + str(widths[j])) for j in range(n)
        ) + " |"

    print("+" + top + "+")
    print(fmt(headers))
    print("+" + sep + "+")
    for r in cells:
        print(fmt(r))
    print("+" + bot + "+")


def bar_chart(labels, values, width=34, unit=""):
    """Render a compact horizontal bar chart in the terminal."""
    if not values or max(values) == 0:
        return
    mx = max(values)
    for lab, val in zip(labels, values):
        fill = int(round(val / mx * width))
        print(f"  {str(lab):<28} {col('green', '#' * fill)}{'.' * (width - fill)}  {val:,}{unit}")


_RAW_INPUT = input


def pause():
    try:
        _RAW_INPUT(col("dim", "\nPress Enter to return to the main menu..."))
    except EOFError:
        pass


def safe_input(prompt: str) -> str:
    try:
        return _RAW_INPUT(prompt)
    except EOFError:
        return ""


def ensure_dirs():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(EXPORT_DIR, exist_ok=True)


def export_csv(df: pd.DataFrame, filename: str) -> str:
    """Export a DataFrame to output/exports/ and report the path."""
    ensure_dirs()
    path = os.path.join(EXPORT_DIR, filename)
    df.to_csv(path, index=False, encoding="utf-8")
    print(col("green", f"  [OK] Exported {len(df):,} rows to {path}"))
    return path


def pct(part, whole):
    return (part / whole * 100) if whole else 0.0


# ---------------------------------------------------------------------------
# Phase 4 & 6: Load & Clean
# ---------------------------------------------------------------------------
def load_dataset(path: str) -> pd.DataFrame:
    if not os.path.exists(path):
        print(col("red", f"ERROR: Dataset not found at '{path}'."))
        print("Please place 'netflix_titles.csv' inside the 'dataset' folder.")
        sys.exit(1)
    return pd.read_csv(path)


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Exact cleaning requirements:
      1. Fill missing country with 'Unknown'
      2. Fill missing director and cast with 'Not Listed'
      3. Fill missing rating with 'Not Rated'
      4. Drop rows missing date_added
      5. Extract year_added from date_added
      6. Verify date_added conversion
    Extra derived columns (non-destructive): month_added, primary_country,
    genre_count, duration_value, duration_unit.
    """
    cleaned = df.copy()
    cleaned.columns = [c.strip() for c in cleaned.columns]

    cleaned["country"] = cleaned["country"].fillna("Unknown")
    cleaned["director"] = cleaned["director"].fillna("Not Listed")
    cleaned["cast"] = cleaned["cast"].fillna("Not Listed")
    cleaned["rating"] = cleaned["rating"].fillna("Not Rated")

    before_drop = len(cleaned)
    cleaned = cleaned.dropna(subset=["date_added"]).copy()
    dropped = before_drop - len(cleaned)

    cleaned["date_added"] = cleaned["date_added"].astype(str).str.strip()
    cleaned["date_added_parsed"] = pd.to_datetime(cleaned["date_added"], errors="coerce")
    parse_failures = int(cleaned["date_added_parsed"].isna().sum())
    if parse_failures > 0:
        cleaned = cleaned.dropna(subset=["date_added_parsed"]).copy()

    cleaned["year_added"] = cleaned["date_added_parsed"].dt.year.astype(int)
    cleaned["month_added"] = cleaned["date_added_parsed"].dt.month.astype(int)
    cleaned["month_name_added"] = cleaned["date_added_parsed"].dt.month_name()
    cleaned["primary_country"] = cleaned["country"].astype(str).str.split(",").str[0].str.strip()
    cleaned["genre_count"] = cleaned["listed_in"].astype(str).str.split(",").apply(len)

    def parse_duration(val):
        digits = "".join(ch for ch in str(val) if ch.isdigit())
        return int(digits) if digits else np.nan

    cleaned["duration_value"] = cleaned["duration"].apply(parse_duration)
    cleaned["duration_unit"] = np.where(cleaned["type"] == "Movie", "min", "seasons")

    cleaned.attrs["rows_before_drop"] = before_drop
    cleaned.attrs["rows_dropped_date_added"] = dropped
    cleaned.attrs["parse_failures"] = parse_failures
    return cleaned


def show_dataset_overview(df: pd.DataFrame, cleaned: pd.DataFrame) -> None:
    print_header("DATASET OVERVIEW - BEFORE CLEANING")
    print(f"  Records : {col('bold', str(df.shape[0]))}     Columns : {col('bold', str(df.shape[1]))}")
    print_sub("Column names")
    print("  " + ", ".join(df.columns.tolist()))
    print_sub("Data types")
    render_table(["Column", "Data Type"], [[c, str(t)] for c, t in df.dtypes.items()],
                 aligns=["<", "<"], max_widths=[20, 20])
    print_sub("Missing values per column")
    miss = df.isnull().sum()
    render_table(["Column", "Missing", "% of rows"],
                 [[c, f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"] for c, n in miss.items()],
                 aligns=["<", ">", ">"], max_widths=[20, 12, 12])

    print_header("DATASET OVERVIEW - AFTER CLEANING")
    render_table(["Cleaning Check", "Value"], [
        ["Records before cleaning", f"{cleaned.attrs.get('rows_before_drop', len(df)):,}"],
        ["Rows dropped (missing date_added)", f"{cleaned.attrs.get('rows_dropped_date_added', 0):,}"],
        ["Date conversion failures", f"{cleaned.attrs.get('parse_failures', 0):,}"],
        ["Records remaining after cleaning", f"{len(cleaned):,}"],
        ["Missing country / director / cast", "0 / 0 / 0"],
        ["Missing rating / date_added", "0 / 0"],
    ], aligns=["<", ">"], max_widths=[44, 18])
    print_sub("date_added -> year_added conversion verification (first 5 rows)")
    render_table(["date_added", "year_added"],
                 cleaned[["date_added", "year_added"]].head(5).values.tolist(),
                 aligns=["<", ">"], max_widths=[24, 14])


# ---------------------------------------------------------------------------
# Phase 7: 10 Required Analysis Functions
# ---------------------------------------------------------------------------
def count_movies_vs_tv_shows(df: pd.DataFrame) -> None:
    print_header("01  MOVIES VS TV SHOWS")
    counts = df["type"].value_counts()
    movies, tv = int(counts.get("Movie", 0)), int(counts.get("TV Show", 0))
    total = movies + tv
    render_table(["Category", "Count", "Percentage"], [
        ["Movies", f"{movies:,}", f"{pct(movies, total):.2f}%"],
        ["TV Shows", f"{tv:,}", f"{pct(tv, total):.2f}%"],
        ["Total", f"{total:,}", "100.00%"],
    ], aligns=["<", ">", ">"], max_widths=[20, 14, 14])
    print_sub("Visual comparison")
    bar_chart(["Movies", "TV Shows"], [movies, tv], unit=f" titles")


def titles_added_each_year(df: pd.DataFrame) -> None:
    print_header("02  NUMBER OF TITLES ADDED EACH YEAR")
    yearly = df.groupby("year_added").size().sort_index()
    rows = [[str(int(y)), f"{int(c):,}", f"{pct(int(c), len(df)):.2f}%"] for y, c in yearly.items()]
    rows.append(["Total", f"{int(yearly.sum()):,}", "100.00%"])
    render_table(["Year Added", "Number of Titles", "Share"], rows,
                 aligns=["<", ">", ">"], max_widths=[16, 20, 14])
    print_sub("Chronological trend")
    bar_chart([str(int(y)) for y in yearly.index], [int(c) for c in yearly.values])
    peak = yearly.idxmax()
    print(f"\n  * Peak addition year: {col('green', str(int(peak)))} "
          f"({int(yearly.max()):,} titles, {pct(int(yearly.max()), len(df)):.2f}% of catalogue)")
    export_csv(yearly.rename("titles_added").reset_index(), "titles_added_each_year.csv")


def top_10_countries(df: pd.DataFrame) -> None:
    print_header("03  TOP 10 PRODUCING COUNTRIES")
    countries = (df["country"].dropna().astype(str).str.split(",").explode().str.strip())
    countries = countries[(countries != "Unknown") & (countries != "")]
    top10 = countries.value_counts().head(10)
    rows = [[str(i), c, f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"]
            for i, (c, n) in enumerate(top10.items(), 1)]
    render_table(["Rank", "Country", "Title Count", "% of cleaned catalogue"], rows,
                 aligns=["<", "<", ">", ">"], max_widths=[8, 30, 16, 24])
    print_sub("Visual ranking")
    bar_chart(top10.index.tolist(), [int(v) for v in top10.values])
    print(col("dim", "\n  Note: Multi-country cells are split; each country receives credit. 'Unknown' excluded."))
    export_csv(top10.rename_axis("country").reset_index(name="title_count"), "top_10_countries.csv")


def top_5_genres(df: pd.DataFrame) -> None:
    print_header("04  TOP 5 MOST COMMON GENRES")
    genres = df["listed_in"].dropna().astype(str).str.split(",").explode().str.strip()
    top5 = genres.value_counts().head(5)
    rows = [[str(i), g, f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"]
            for i, (g, n) in enumerate(top5.items(), 1)]
    render_table(["Rank", "Genre", "Count", "% of cleaned catalogue"], rows,
                 aligns=["<", "<", ">", ">"], max_widths=[8, 40, 12, 24])
    print_sub("Visual ranking")
    bar_chart(top5.index.tolist(), [int(v) for v in top5.values])
    print(col("dim", "\n  Note: Titles can belong to multiple genres."))
    export_csv(top5.rename_axis("genre").reset_index(name="count"), "top_5_genres.csv")


def rating_distribution(df: pd.DataFrame) -> None:
    print_header("05  RATING DISTRIBUTION")
    ratings = df["rating"].value_counts()
    rows = [[str(r), f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"] for r, n in ratings.items()]
    rows.append(["Total", f"{len(df):,}", "100.00%"])
    render_table(["Rating", "Count", "Percentage"], rows,
                 aligns=["<", ">", ">"], max_widths=[18, 14, 14])
    print_sub("Top 10 ratings by volume")
    bar_chart(ratings.head(10).index.tolist(), [int(v) for v in ratings.head(10).values], unit=" titles")
    export_csv(ratings.rename_axis("rating").reset_index(name="count"), "rating_distribution.csv")


def oldest_and_newest(df: pd.DataFrame) -> None:
    print_header("06  OLDEST AND NEWEST RELEASE YEARS")
    oldest, newest = int(df["release_year"].min()), int(df["release_year"].max())
    render_table(["Metric", "Release Year", "Titles"], [
        ["Oldest release year", str(oldest), f"{int((df['release_year'] == oldest).sum()):,}"],
        ["Newest release year", str(newest), f"{int((df['release_year'] == newest).sum()):,}"],
    ], aligns=["<", ">", ">"], max_widths=[26, 16, 12])
    oldest_titles = df.loc[df["release_year"] == oldest, ["title", "type", "country"]]
    print_sub(f"Title(s) released in {oldest}")
    render_table(["Title", "Type", "Country"],
                 oldest_titles.head(10).values.tolist(),
                 aligns=["<", "<", "<"], max_widths=[52, 12, 28])
    print(f"\n  Release-year span: {col('bold', str(newest - oldest))} years")


def search_titles_by_keyword(df: pd.DataFrame) -> None:
    print_header("07  SEARCH TITLES BY KEYWORD")
    keyword = safe_input("  Enter a keyword to search in titles: ").strip()
    if not keyword:
        print(col("yellow", "  [!] No keyword entered. Please try again."))
        return
    mask = df["title"].astype(str).str.contains(keyword, case=False, na=False)
    results = df.loc[mask, ["title", "type", "release_year", "country", "rating"]]
    if results.empty:
        print(col("red", f"  [X] No titles found matching '{keyword}'."))
        print("    Tip: Try a shorter keyword, e.g. 'love', 'star', or 'city'.")
        return
    print(col("green", f"  [OK] Found {len(results):,} title(s) matching '{keyword}'"))
    rows = [[str(i), r["title"], r["type"], str(int(r["release_year"])), r["country"], r["rating"]]
            for i, (_, r) in enumerate(results.head(30).iterrows(), 1)]
    render_table(["#", "Title", "Type", "Released", "Country", "Rating"], rows,
                 aligns=["<", "<", "<", ">", "<", "<"],
                 max_widths=[5, 48, 10, 10, 28, 10])
    if len(results) > 30:
        print(col("dim", f"  ... showing first 30 of {len(results):,} results."))
    export_csv(results, f"search_{''.join(ch for ch in keyword if ch.isalnum())[:20] or 'keyword'}.csv")


def content_added_in_year(df: pd.DataFrame) -> None:
    print_header("08  CONTENT ADDED IN A SPECIFIC YEAR")
    year_input = safe_input("  Enter a year (e.g., 2019): ").strip()
    if not year_input.isdigit() or len(year_input) != 4:
        print(col("red", "  [X] Invalid input. Please enter a 4-digit numeric year (e.g., 2019)."))
        return
    year = int(year_input)
    min_year, max_year = int(df["year_added"].min()), int(df["year_added"].max())
    if year < min_year or year > max_year:
        print(col("red", f"  [X] No data available for {year}."))
        print(f"    Valid range in this dataset: {min_year}-{max_year}.")
        return
    results = df[df["year_added"] == year]
    if results.empty:
        print(col("yellow", f"  [!] No titles were added in {year}."))
        return
    movies = int((results["type"] == "Movie").sum())
    shows = int((results["type"] == "TV Show").sum())
    print(col("green", f"  [OK] {len(results):,} titles added in {year}"))
    render_table(["Category", "Count", "Share"], [
        ["Movies", f"{movies:,}", f"{pct(movies, len(results)):.2f}%"],
        ["TV Shows", f"{shows:,}", f"{pct(shows, len(results)):.2f}%"],
    ], aligns=["<", ">", ">"], max_widths=[18, 12, 12])
    rows = [[str(i), r["title"], r["type"], str(int(r["release_year"])), r["rating"]]
            for i, (_, r) in enumerate(results.head(25).iterrows(), 1)]
    render_table(["#", "Title", "Type", "Released", "Rating"], rows,
                 aligns=["<", "<", "<", ">", "<"], max_widths=[5, 52, 10, 10, 10])
    if len(results) > 25:
        print(col("dim", f"  ... showing first 25 of {len(results):,} titles."))
    export_csv(results[["title", "type", "release_year", "country", "rating", "listed_in"]],
               f"content_added_{year}.csv")


def total_unique_countries(df: pd.DataFrame) -> None:
    print_header("09  TOTAL UNIQUE COUNTRIES")
    countries = df["country"].dropna().astype(str).str.split(",").explode().str.strip()
    known = countries[(countries != "Unknown") & (countries != "")]
    unique = sorted(known.unique())
    render_table(["Metric", "Value"], [
        ["Total unique countries (excluding 'Unknown')", f"{len(unique):,}"],
        ["Titles with country = 'Unknown'", f"{int((df['country'] == 'Unknown').sum()):,}"],
        ["Total country mentions (multi-country split)", f"{len(known):,}"],
    ], aligns=["<", ">"], max_widths=[48, 14])
    print_sub("Countries (alphabetical, 4 columns)")
    for i in range(0, len(unique), 4):
        print("  " + "".join(f"{c:<30}" for c in unique[i:i + 4]))
    export_csv(pd.DataFrame({"country": unique}), "unique_countries.csv")


def release_year_summary_statistics(df: pd.DataFrame) -> None:
    print_header("10  RELEASE YEAR SUMMARY STATISTICS (NUMPY)")
    years = df["release_year"].dropna().to_numpy(dtype=float)
    if years.size == 0:
        print(col("red", "  No release-year data available."))
        return
    stats = [
        ("Count (valid numeric values)", f"{int(years.size):,}"),
        ("Mean", f"{np.mean(years):.2f}"),
        ("Median", f"{np.median(years):.2f}"),
        ("Minimum", f"{np.min(years):.0f}"),
        ("Maximum", f"{np.max(years):.0f}"),
        ("Standard Deviation", f"{np.std(years):.2f}"),
        ("Variance", f"{np.var(years):.2f}"),
        ("25th Percentile (Q1)", f"{np.percentile(years, 25):.2f}"),
        ("75th Percentile (Q3)", f"{np.percentile(years, 75):.2f}"),
    ]
    render_table(["Statistic", "Value"], stats, aligns=["<", ">"], max_widths=[36, 16])
    print(col("dim", "\n  Computed with NumPy on valid numeric release_year values after cleaning."))


# ---------------------------------------------------------------------------
# Phase 8: Menu (exact required display)
# ---------------------------------------------------------------------------
def display_menu() -> None:
    print("\n========== NETFLIX CONTENT EXPLORER ==========")
    print()
    print("1. Count Movies vs TV Shows")
    print("2. Number of Titles Added Each Year")
    print("3. Top 10 Producing Countries")
    print("4. Top 5 Most Common Genres")
    print("5. Rating Distribution")
    print("6. Oldest and Newest Release Years")
    print("7. Search Titles by Keyword")
    print("8. Content Added in a Specific Year")
    print("9. Total Unique Countries")
    print("10. Release Year Summary Statistics")
    print("11. Quit")
    print()
    print("==============================================")


MENU_ACTIONS = {
    "1": count_movies_vs_tv_shows,
    "2": titles_added_each_year,
    "3": top_10_countries,
    "4": top_5_genres,
    "5": rating_distribution,
    "6": oldest_and_newest,
    "7": search_titles_by_keyword,
    "8": content_added_in_year,
    "9": total_unique_countries,
    "10": release_year_summary_statistics,
}


def run_menu(df: pd.DataFrame) -> None:
    while True:
        display_menu()
        choice = safe_input(col("cyan", "Enter your choice (0 or 11 to quit): ")).strip()
        if choice in MENU_ACTIONS:
            MENU_ACTIONS[choice](df)
            pause()
        elif choice in ("11", "0", "q", "Q", "quit", "exit"):
            print(col("green", "\n  [OK] Thank you for using Netflix Content Explorer. Goodbye!"))
            break
        else:
            print(col("red", f"\n  [X] Invalid choice: '{choice}'. Please enter 1-11 (or 0 to quit)."))


# ---------------------------------------------------------------------------
# Demo / scripted runs + result summary
# ---------------------------------------------------------------------------
def run_demo(df: pd.DataFrame) -> None:
    """Non-interactive demonstration of every required menu operation."""
    for key in [str(i) for i in range(1, 7)]:
        MENU_ACTIONS[key](df)
    print_header("07  SEARCH TITLES BY KEYWORD (DEMO: VALID + INVALID)")
    for kw in ["love", "zzzzzznotfound"]:
        mask = df["title"].astype(str).str.contains(kw, case=False, na=False)
        res = df.loc[mask, ["title", "type", "release_year", "country"]]
        print(f"\n  Keyword '{kw}' -> {len(res):,} match(es)")
        if res.empty:
            print(col("red", "  [X] No titles found matching 'zzzzzznotfound'."))
        else:
            render_table(["#", "Title", "Type", "Released"],
                         [[str(i), r["title"], r["type"], str(int(r["release_year"]))]
                          for i, (_, r) in enumerate(res.head(5).iterrows(), 1)],
                         aligns=["<", "<", "<", ">"], max_widths=[5, 50, 12, 12])
    print_header("08  CONTENT ADDED IN A SPECIFIC YEAR (DEMO: VALID + INVALID)")
    for year_input in ["2019", "1900", "abcd"]:
        print_sub(f"Input: '{year_input}'")
        if not year_input.isdigit() or len(year_input) != 4:
            print(col("red", "  [X] Invalid input. Please enter a 4-digit numeric year."))
            continue
        yr = int(year_input)
        lo, hi = int(df["year_added"].min()), int(df["year_added"].max())
        if yr < lo or yr > hi:
            print(col("red", f"  [X] No data available for {yr}. Valid range: {lo}-{hi}."))
            continue
        res = df[df["year_added"] == yr]
        print(col("green", f"  [OK] {len(res):,} titles added in {yr} "
                           f"(Movies: {int((res['type'] == 'Movie').sum()):,}, "
                           f"TV Shows: {int((res['type'] == 'TV Show').sum()):,})"))
    MENU_ACTIONS["9"](df)
    MENU_ACTIONS["10"](df)
    print_header("END OF DEMONSTRATION")


def run_scripted(df: pd.DataFrame) -> None:
    """Feed scripted menu inputs to test validation and every option 1-11."""
    global safe_input
    answers = iter([
        "1", "2", "3", "4", "5", "6",
        "7", "love", "7", "zzzzzznotfound",
        "8", "2019", "8", "1900", "8", "abcd",
        "9", "10", "99", "0",
    ])
    real_input = safe_input

    def scripted_input(prompt=""):
        try:
            val = next(answers)
        except StopIteration:
            val = "0"
        print(prompt + val)
        return val

    safe_input = scripted_input
    try:
        run_menu(df)
    finally:
        safe_input = real_input


def save_results_summary(df: pd.DataFrame) -> None:
    ensure_dirs()
    countries = df["country"].dropna().astype(str).str.split(",").explode().str.strip()
    countries = countries[(countries != "Unknown") & (countries != "")]
    genres = df["listed_in"].dropna().astype(str).str.split(",").explode().str.strip()
    years = df["release_year"].dropna().to_numpy(dtype=float)
    yearly = df.groupby("year_added").size().sort_index()
    top10 = countries.value_counts().head(10)
    top5 = genres.value_counts().head(5)
    ratings = df["rating"].value_counts()
    counts = df["type"].value_counts()
    movies, tv = int(counts.get("Movie", 0)), int(counts.get("TV Show", 0))

    L = []
    add = L.append
    add("=" * 70)
    add("NETFLIX CONTENT EXPLORER - ANALYSIS RESULTS (PRO EDITION)")
    add("=" * 70)
    add(f"Generated on: {pd.Timestamp.now():%Y-%m-%d %H:%M:%S}")
    add(f"Records after cleaning: {len(df):,}  (from {df.attrs.get('rows_before_drop', len(df)):,})")
    add("")
    add("1. MOVIES VS TV SHOWS")
    add(f"   Movies   : {movies:,} ({pct(movies, len(df)):.2f}%)")
    add(f"   TV Shows : {tv:,} ({pct(tv, len(df)):.2f}%)")
    add("")
    add("2. TITLES ADDED EACH YEAR")
    for y, c in yearly.items():
        add(f"   {int(y)} : {int(c):,}")
    add(f"   Peak year: {int(yearly.idxmax())} ({int(yearly.max()):,} titles)")
    add("")
    add("3. TOP 10 PRODUCING COUNTRIES")
    for i, (c, n) in enumerate(top10.items(), 1):
        add(f"   {i:>2}. {c:<25} {int(n):,}")
    add("")
    add("4. TOP 5 MOST COMMON GENRES")
    for i, (g, n) in enumerate(top5.items(), 1):
        add(f"   {i:>2}. {g:<35} {int(n):,}")
    add("")
    add("5. RATING DISTRIBUTION")
    for r, n in ratings.items():
        add(f"   {str(r):<12} {int(n):>5,} ({pct(int(n), len(df)):.2f}%)")
    add("")
    add("6. OLDEST AND NEWEST RELEASE YEARS")
    add(f"   Oldest: {int(df['release_year'].min())}")
    add(f"   Newest: {int(df['release_year'].max())}")
    add("")
    add("9. TOTAL UNIQUE COUNTRIES")
    add(f"   Unique countries (excluding Unknown): {len(countries.unique())}")
    add(f"   Titles with country = 'Unknown': {int((df['country'] == 'Unknown').sum())}")
    add("")
    add("10. RELEASE YEAR SUMMARY STATISTICS (NUMPY)")
    add(f"   Mean: {np.mean(years):.2f} | Median: {np.median(years):.2f}")
    add(f"   Min: {np.min(years):.0f} | Max: {np.max(years):.0f}")
    add(f"   Std Dev: {np.std(years):.2f} | Variance: {np.var(years):.2f}")
    add("")
    add("=" * 70)
    add("THREE KEY INSIGHTS (computed from actual results)")
    add("=" * 70)
    add(f"1. Movies dominate the catalogue: {movies:,} Movies ({pct(movies,len(df)):.2f}%) "
        f"vs {tv:,} TV Shows ({pct(tv,len(df)):.2f}%). Netflix's catalogue is movie-heavy,")
    add("   while TV shows form a substantial and strategically important share.")
    add(f"2. Addition activity peaked in {int(yearly.idxmax())} with {int(yearly.max()):,} titles, "
        f"up from {int(yearly.loc[2008]):,} in 2008 - showing")
    add("   Netflix's rapid catalogue expansion through 2017-2020, followed by a lower 2021 count")
    add("   consistent with this dataset's snapshot cutoff.")
    add(f"3. {top10.index[0]} leads production ({int(top10.iloc[0]):,} titles), followed by "
        f"{top10.index[1]} ({int(top10.iloc[1]):,}) and {top10.index[2]} ({int(top10.iloc[2]):,}).")
    add(f"   With {len(countries.unique())} unique countries, the catalogue has wide international reach.")
    add("")
    add("Generated by netflix_explorer.py")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main() -> None:
    banner()
    print("  Loading dataset...")
    raw_df = load_dataset(DATASET_PATH)
    print(col("green", f"  [OK] Loaded {raw_df.shape[0]:,} rows x {raw_df.shape[1]} columns"))
    cleaned = clean_dataset(raw_df)
    print(col("green", f"  [OK] Cleaned: {len(cleaned):,} rows remaining"))
    show_dataset_overview(raw_df, cleaned)

    if "--demo" in sys.argv:
        run_demo(cleaned)
        save_results_summary(cleaned)
        print(col("green", f"  [OK] Summary saved to {OUTPUT_PATH}"))
    elif "--scripted" in sys.argv:
        run_scripted(cleaned)
        save_results_summary(cleaned)
    else:
        run_menu(cleaned)
        save_results_summary(cleaned)
        print(col("green", f"  [OK] Summary saved to {OUTPUT_PATH}"))


if __name__ == "__main__":
    main()

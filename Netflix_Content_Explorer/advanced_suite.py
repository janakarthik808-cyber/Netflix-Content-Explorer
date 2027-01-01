"""
===============================================================================
 NETFLIX CONTENT EXPLORER -- PRO ANALYTICS SUITE
===============================================================================
 Companion advanced module for netflix_explorer.py.
 Adds deeper, interview-worthy analyses while staying strictly inside the
 dataset-analysis scope (no machine learning, no IoT, no fabricated numbers):

  1. Executive KPI Dashboard
  2. Data Quality Audit (before/after cleaning)
  3. Movie vs TV Trend by Year Added
  4. Genre x Type Cross-Analysis
  5. Rating x Type Cross-Analysis
  6. Top Directors & Cast Members
  7. Duration Analytics (minute / season distributions)
  8. Country Deep-Dive Explorer
  9. Monthly Addition Seasonality
 10. Multi-Filter Smart Search + CSV export
 11. Content Recommender (similarity by genre/country/type)
 12. Generate Visual Charts (6 PNGs)
 13. Generate HTML Dashboard Report
 14. Export Cleaned Dataset & Summary Tables
 15. Quit

Run:
    python advanced_suite.py           # interactive Pro menu
    python advanced_suite.py --all     # run all modules, charts, HTML report
"""

import os
import sys
import base64
import pandas as pd
import numpy as np

if hasattr(sys.stdout, "reconfigure") and not (sys.stdout.encoding or "").lower().startswith("utf"):
    sys.stdout.reconfigure(encoding="ascii", errors="backslashreplace")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from netflix_explorer import (
    DATASET_PATH, OUTPUT_DIR, EXPORT_DIR,
    load_dataset, clean_dataset, show_dataset_overview,
    print_header, print_sub, render_table, bar_chart,
    pause, safe_input, export_csv, pct, banner, col, ensure_dirs,
)

# Local paths (kept independent of core module constants)
CHARTS_DIR = os.path.join("output", "charts")
REPORTS_DIR = "reports"
HTML_REPORT_PATH = os.path.join(REPORTS_DIR, "Netflix_Pro_Dashboard.html")


def ensure_pro_dirs():
    ensure_dirs()
    os.makedirs(CHARTS_DIR, exist_ok=True)
    os.makedirs(REPORTS_DIR, exist_ok=True)


def unique_items(series):
    """Split comma-separated multi-value cells into a cleaned Series."""
    return (series.dropna().astype(str).str.split(",").explode().str.strip())


def valid_names(series, exclude=("Unknown", "Not Listed")):
    s = unique_items(series)
    return s[~s.isin(exclude) & (s != "")]


def kpi_dashboard(raw, df):
    print_header("PRO 01 -- EXECUTIVE KPI DASHBOARD")
    countries = valid_names(df["country"])
    genres = valid_names(df["listed_in"])
    movies = int((df["type"] == "Movie").sum())
    shows = int((df["type"] == "TV Show").sum())
    movies_df = df[df["type"] == "Movie"]
    shows_df = df[df["type"] == "TV Show"]

    render_table(["Key Performance Indicator", "Value"], [
        ["Raw records loaded", f"{len(raw):,}"],
        ["Records after cleaning", f"{len(df):,}"],
        ["Rows removed (missing date_added)", f"{len(raw) - len(df):,}"],
        ["Movies", f"{movies:,} ({pct(movies, len(df)):.2f}%)"],
        ["TV Shows", f"{shows:,} ({pct(shows, len(df)):.2f}%)"],
        ["Unique countries (excl. Unknown)", f"{countries.nunique():,}"],
        ["Unique genres", f"{genres.nunique():,}"],
        ["Unique directors (excl. Not Listed)", f"{valid_names(df['director']).nunique():,}"],
        ["Release year span", f"{int(df['release_year'].min())}-{int(df['release_year'].max())}"],
        ["Year added span", f"{int(df['year_added'].min())}-{int(df['year_added'].max())}"],
        ["Mean release year", f"{df['release_year'].mean():.2f}"],
        ["Median release year", f"{df['release_year'].median():.2f}"],
        ["Mean genres per title", f"{df['genre_count'].mean():.2f}"],
        ["Mean movie duration (min)", f"{movies_df['duration_value'].mean():.2f}"],
        ["Median TV seasons", f"{shows_df['duration_value'].median():.2f}"],
        ["Peak addition year", f"{int(df['year_added'].value_counts().idxmax())} "
                               f"({int(df['year_added'].value_counts().max()):,} titles)"],
    ], aligns=["<", ">"], max_widths=[42, 30])


def data_quality_audit(raw, df):
    print_header("PRO 02 -- DATA QUALITY AUDIT (BEFORE VS AFTER)")
    rows = []
    for c in raw.columns:
        before = int(raw[c].isnull().sum())
        after = int(df[c].isnull().sum()) if c in df.columns else 0
        rows.append([c, f"{before:,}", f"{pct(before, len(raw)):.2f}%",
                     f"{after:,}", f"{pct(after, len(df)):.2f}%"])
    render_table(["Column", "Missing Before", "% Before", "Missing After", "% After"],
                 rows, aligns=["<", ">", ">", ">", ">"], max_widths=[16, 16, 12, 15, 12])
    print_sub("Cleaning action log")
    render_table(["Step", "Action", "Result"], [
        ["1", "Fill missing country", "'Unknown'"],
        ["2", "Fill missing director / cast", "'Not Listed'"],
        ["3", "Fill missing rating", "'Not Rated'"],
        ["4", "Drop rows missing date_added", f"{df.attrs.get('rows_dropped_date_added', 0)} rows dropped"],
        ["5", "Parse date_added -> year_added", f"{df.attrs.get('parse_failures', 0)} parse failures"],
        ["6", "Preserve original dataset", "raw_df kept in memory separately"],
    ], aligns=["<", "<", "<"], max_widths=[8, 36, 30])
    print(col("green", f"\n  [OK] Record retention: {len(df):,}/{len(raw):,} ({pct(len(df), len(raw)):.2f}%)"))
    export_csv(pd.DataFrame(rows, columns=["column", "missing_before", "pct_before",
                                           "missing_after", "pct_after"]),
               "data_quality_audit.csv")


def movie_tv_trend(df):
    print_header("PRO 03 -- MOVIE VS TV SHOW TREND BY YEAR ADDED")
    pivot = (df.pivot_table(index="year_added", columns="type", values="show_id",
                            aggfunc="count", fill_value=0)
             .sort_index().reset_index())
    pivot["Total"] = pivot.get("Movie", 0) + pivot.get("TV Show", 0)
    pivot["Movie_Share_%"] = np.where(pivot["Total"] > 0,
                                      pivot.get("Movie", 0) / pivot["Total"] * 100, 0)
    rows = [[str(int(r["year_added"])), f"{int(r.get('Movie', 0)):,}",
             f"{int(r.get('TV Show', 0)):,}", f"{int(r['Total']):,}",
             f"{r['Movie_Share_%']:.1f}%"] for _, r in pivot.iterrows()]
    render_table(["Year Added", "Movies", "TV Shows", "Total", "Movie Share"],
                 rows, aligns=["<", ">", ">", ">", ">"], max_widths=[14, 12, 12, 12, 14])
    early = pivot[pivot["year_added"] <= 2015]["Movie_Share_%"].mean()
    recent = pivot[pivot["year_added"] >= 2018]["Movie_Share_%"].mean()
    print_sub("Strategic signal")
    print(f"  Movie share: {early:.1f}% (2008-2015) -> {recent:.1f}% (2018-2021), "
          f"change = {recent - early:+.1f} percentage points")
    export_csv(pivot, "movie_vs_tv_trend.csv")


def genre_type_cross(df):
    print_header("PRO 04 -- GENRE x TYPE CROSS-ANALYSIS")
    exploded = df[["title", "type", "listed_in"]].reset_index(drop=True).copy()
    exploded["genre"] = unique_items(exploded["listed_in"]).reset_index(drop=True)
    cross = pd.crosstab(exploded["genre"], exploded["type"])
    cross["Total"] = cross.sum(axis=1)
    top = cross.sort_values("Total", ascending=False).head(12)
    rows = [[g, f"{int(r.get('Movie', 0)):,}", f"{int(r.get('TV Show', 0)):,}",
             f"{int(r['Total']):,}", f"{pct(int(r['Total']), len(df)):.1f}%"]
            for g, r in top.iterrows()]
    render_table(["Genre", "Movies", "TV Shows", "Total", "% of Titles"],
                 rows, aligns=["<", ">", ">", ">", ">"], max_widths=[36, 12, 12, 12, 14])
    export_csv(cross.sort_values("Total", ascending=False).reset_index(),
               "genre_type_crosstab.csv")


def rating_type_cross(df):
    print_header("PRO 05 -- RATING x TYPE CROSS-ANALYSIS")
    cross = pd.crosstab(df["rating"], df["type"])
    cross["Total"] = cross.sum(axis=1)
    cross["Share_%"] = cross["Total"] / len(df) * 100
    rows = [[str(r), f"{int(v.get('Movie', 0)):,}", f"{int(v.get('TV Show', 0)):,}",
             f"{int(v['Total']):,}", f"{v['Share_%']:.2f}%"]
            for r, v in cross.sort_values("Total", ascending=False).iterrows()]
    render_table(["Rating", "Movies", "TV Shows", "Total", "Share"],
                 rows, aligns=["<", ">", ">", ">", ">"], max_widths=[16, 12, 12, 12, 12])
    print_sub("Most common rating per content type")
    for t in ["Movie", "TV Show"]:
        sub = df[df["type"] == t]["rating"].value_counts()
        print(f"  {t:<10}: {sub.index[0]} ({int(sub.iloc[0]):,}, {pct(int(sub.iloc[0]), (df['type'] == t).sum()):.2f}%)")
    export_csv(cross.sort_values("Total", ascending=False).reset_index(),
               "rating_type_crosstab.csv")


def top_people(df):
    print_header("PRO 06 -- TOP DIRECTORS & CAST MEMBERS")
    directors = valid_names(df["director"])
    cast = valid_names(df["cast"])
    print_sub("Top 10 Directors (multi-director cells split; 'Not Listed' excluded)")
    top_d = directors.value_counts().head(10)
    render_table(["Rank", "Director", "Titles"],
                 [[str(i), d, f"{int(n):,}"] for i, (d, n) in enumerate(top_d.items(), 1)],
                 aligns=["<", "<", ">"], max_widths=[8, 38, 12])
    print_sub("Top 10 Cast Members (multi-cast cells split)")
    top_c = cast.value_counts().head(10)
    render_table(["Rank", "Cast Member", "Appearances"],
                 [[str(i), c, f"{int(n):,}"] for i, (c, n) in enumerate(top_c.items(), 1)],
                 aligns=["<", "<", ">"], max_widths=[8, 38, 14])
    export_csv(top_d.rename_axis("director").reset_index(name="titles"), "top_directors.csv")
    export_csv(top_c.rename_axis("cast_member").reset_index(name="appearances"), "top_cast.csv")


def duration_analytics(df):
    print_header("PRO 07 -- DURATION ANALYTICS")
    movies = df[df["type"] == "Movie"]["duration_value"].dropna()
    shows = df[df["type"] == "TV Show"]["duration_value"].dropna()
    stats = [
        ["Movies (minutes)", "Count", f"{int(movies.size):,}"],
        ["Movies (minutes)", "Mean", f"{movies.mean():.2f} min"],
        ["Movies (minutes)", "Median", f"{movies.median():.2f} min"],
        ["Movies (minutes)", "Std Dev", f"{movies.std():.2f} min"],
        ["Movies (minutes)", "Min / Max", f"{movies.min():.0f} / {movies.max():.0f} min"],
        ["TV Shows (seasons)", "Count", f"{int(shows.size):,}"],
        ["TV Shows (seasons)", "Mean", f"{shows.mean():.2f} seasons"],
        ["TV Shows (seasons)", "Median", f"{shows.median():.2f} seasons"],
        ["TV Shows (seasons)", "Std Dev", f"{shows.std():.2f} seasons"],
        ["TV Shows (seasons)", "Min / Max", f"{shows.min():.0f} / {shows.max():.0f} seasons"],
    ]
    render_table(["Category", "Statistic", "Value"], stats,
                 aligns=["<", "<", ">"], max_widths=[22, 16, 22])
    print_sub("Longest 5 Movies")
    long = df[df["type"] == "Movie"].nlargest(5, "duration_value")[["title", "duration_value", "release_year"]]
    render_table(["Title", "Minutes", "Released"],
                 [[r["title"], f"{int(r['duration_value'])}", str(int(r["release_year"]))]
                  for _, r in long.iterrows()],
                 aligns=["<", ">", ">"], max_widths=[50, 12, 12])
    print_sub("TV Shows with Most Seasons")
    seasons = df[df["type"] == "TV Show"].nlargest(5, "duration_value")[["title", "duration_value", "release_year"]]
    render_table(["Title", "Seasons", "Released"],
                 [[r["title"], f"{int(r['duration_value'])}", str(int(r["release_year"]))]
                  for _, r in seasons.iterrows()],
                 aligns=["<", ">", ">"], max_widths=[50, 12, 12])


def country_deep_dive(df):
    print_header("PRO 08 -- COUNTRY DEEP-DIVE EXPLORER")
    countries = sorted(valid_names(df["country"]).unique())
    print(f"  Available countries: {len(countries)}  (type a full name)")
    name = safe_input("  Enter a country name (e.g., India): ").strip()
    if not name:
        print(col("yellow", "  [!] No country entered."))
        return
    # Match exact or case-insensitive
    hits = [c for c in countries if c.lower() == name.lower()]
    if not hits:
        suggestions = [c for c in countries if name.lower() in c.lower()][:8]
        print(col("red", f"  [X] Country '{name}' not found."))
        if suggestions:
            print("      Did you mean: " + ", ".join(suggestions))
        return
    country = hits[0]
    mask = df["country"].astype(str).str.split(",").apply(
        lambda lst: country in [x.strip() for x in lst]
    )
    sub = df[mask]
    render_table(["Metric", "Value"], [
        ["Country", country],
        ["Total titles", f"{len(sub):,}"],
        ["Movies", f"{int((sub['type'] == 'Movie').sum()):,}"],
        ["TV Shows", f"{int((sub['type'] == 'TV Show').sum()):,}"],
        ["Release year range", f"{int(sub['release_year'].min())}-{int(sub['release_year'].max())}"],
        ["Peak addition year", str(int(sub['year_added'].value_counts().idxmax()))],
        ["Mean release year", f"{sub['release_year'].mean():.2f}"],
    ], aligns=["<", ">"], max_widths=[30, 26])
    print_sub("Top 5 genres in this country")
    g = valid_names(sub["listed_in"]).value_counts().head(5)
    bar_chart(g.index.tolist(), [int(v) for v in g.values])
    print_sub("Top 5 ratings")
    r = sub["rating"].value_counts().head(5)
    render_table(["Rating", "Count", "Share"],
                 [[str(k), f"{int(v):,}", f"{pct(int(v), len(sub)):.2f}%"] for k, v in r.items()],
                 aligns=["<", ">", ">"], max_widths=[16, 12, 12])
    export_csv(sub[["title", "type", "release_year", "rating", "listed_in"]],
               f"country_{''.join(ch for ch in country if ch.isalnum()).lower()}.csv")


def seasonality(df):
    print_header("PRO 09 -- MONTHLY ADDITION SEASONALITY")
    monthly = df.groupby(["month_added", "month_name_added"]).size().reset_index(name="titles")
    order = ["January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November", "December"]
    monthly["_o"] = monthly["month_name_added"].apply(lambda x: order.index(x) if x in order else 99)
    monthly = monthly.sort_values("_o")
    render_table(["Month", "Titles Added", "Share"],
                 [[m, f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"]
                  for m, n in zip(monthly["month_name_added"], monthly["titles"])],
                 aligns=["<", ">", ">"], max_widths=[16, 16, 12])
    bar_chart(monthly["month_name_added"].tolist(), [int(v) for v in monthly["titles"]])
    export_csv(monthly[["month_added", "month_name_added", "titles"]], "monthly_seasonality.csv")


def smart_search(df):
    print_header("PRO 10 -- MULTI-FILTER SMART SEARCH")
    print("  Leave any field blank to skip that filter.\n")
    keyword = safe_input("  Keyword in title/description : ").strip()
    typ = safe_input("  Type (Movie / TV Show)       : ").strip()
    country = safe_input("  Country (exact or partial)   : ").strip()
    genre = safe_input("  Genre (partial)              : ").strip()
    rating = safe_input("  Rating (e.g. TV-MA, PG-13)   : ").strip()
    yr_from = safe_input("  Release year from            : ").strip()
    yr_to = safe_input("  Release year to              : ").strip()

    res = df.copy()
    if keyword:
        q = keyword.lower()
        res = res[res["title"].str.lower().str.contains(q, na=False) |
                  res["description"].str.lower().str.contains(q, na=False)]
    if typ:
        res = res[res["type"].str.lower() == typ.lower()]
    if country:
        res = res[res["country"].str.lower().str.contains(country.lower(), na=False)]
    if genre:
        res = res[res["listed_in"].str.lower().str.contains(genre.lower(), na=False)]
    if rating:
        res = res[res["rating"].str.lower() == rating.lower()]
    if yr_from.isdigit():
        res = res[res["release_year"] >= int(yr_from)]
    if yr_to.isdigit():
        res = res[res["release_year"] <= int(yr_to)]

    if res.empty:
        print(col("red", "  [X] No titles match the selected filters."))
        return
    print(col("green", f"  [OK] {len(res):,} matching title(s):"))
    rows = [[str(i), r["title"], r["type"], str(int(r["release_year"])), r["country"], r["rating"]]
            for i, (_, r) in enumerate(res.head(25).iterrows(), 1)]
    render_table(["#", "Title", "Type", "Released", "Country", "Rating"], rows,
                 aligns=["<", "<", "<", ">", "<", "<"],
                 max_widths=[5, 44, 10, 10, 24, 10])
    if len(res) > 25:
        print(col("dim", f"  ... showing first 25 of {len(res):,}"))
    export_csv(res[["show_id", "title", "type", "release_year", "country",
                    "rating", "duration", "listed_in", "date_added"]],
               "smart_search_results.csv")


def recommender(df):
    print_header("PRO 11 -- CONTENT RECOMMENDER (OVERLAP SCORING)")
    print(col("dim", "  Rule-based similarity: shared genres + country + same type. No ML models."))
    title = safe_input("  Enter a title you like (exact or partial): ").strip()
    if not title:
        print(col("yellow", "  [!] No title entered."))
        return
    matches = df[df["title"].str.lower().str.contains(title.lower(), na=False)]
    if matches.empty:
        print(col("red", f"  [X] Title '{title}' not found."))
        return
    base = matches.iloc[0]
    base_genres = set(g.strip() for g in str(base["listed_in"]).split(","))
    base_countries = set(c.strip() for c in str(base["country"]).split(","))

    cand = df[df["show_id"] != base["show_id"]].copy()
    def score(row):
        g = set(x.strip() for x in str(row["listed_in"]).split(","))
        c = set(x.strip() for x in str(row["country"]).split(","))
        s = len(g & base_genres) * 2
        if c & base_countries:
            s += 2
        if row["type"] == base["type"]:
            s += 1
        if abs(int(row["release_year"]) - int(base["release_year"])) <= 3:
            s += 1
        return s
    cand["score"] = cand.apply(score, axis=1)
    top = cand[cand["score"] > 0].sort_values(["score", "release_year"],
                                              ascending=[False, False]).head(10)
    print(col("green", f"  Based on: '{base['title']}' ({base['type']}, {int(base['release_year'])})"))
    if top.empty:
        print(col("yellow", "  [!] No similar titles found."))
        return
    render_table(["#", "Recommended Title", "Type", "Year", "Genre", "Score"],
                 [[str(i), r["title"], r["type"], str(int(r["release_year"])),
                   str(r["listed_in"])[:38], f"{int(r['score'])}"]
                  for i, (_, r) in enumerate(top.iterrows(), 1)],
                 aligns=["<", "<", "<", ">", "<", ">"],
                 max_widths=[5, 44, 10, 8, 38, 8])
    export_csv(top[["title", "type", "release_year", "country", "listed_in", "score"]],
               "recommendations.csv")


# ---------------------------------------------------------------------------
# Charts (Matplotlib, Agg backend)
# ---------------------------------------------------------------------------
def _style():
    plt.rcParams.update({
        "figure.facecolor": "#0f172a", "axes.facecolor": "#1e293b",
        "axes.edgecolor": "#475569", "axes.labelcolor": "#e2e8f0",
        "xtick.color": "#cbd5e1", "ytick.color": "#cbd5e1",
        "text.color": "#f8fafc", "grid.color": "#334155",
        "font.size": 9,
    })


def generate_charts(df, verbose=True):
    ensure_pro_dirs()
    _style()
    made = []

    def save(fig, name):
        path = os.path.join(CHARTS_DIR, name)
        fig.tight_layout()
        fig.savefig(path, dpi=130)
        plt.close(fig)
        made.append(path)

    # 1. Movies vs TV shows
    fig, ax = plt.subplots(figsize=(6, 4))
    counts = df["type"].value_counts()
    ax.bar(counts.index, counts.values, color=["#e50914", "#38bdf8"], width=0.55)
    ax.set_title("Movies vs TV Shows", fontweight="bold", color="#ffffff")
    ax.set_ylabel("Titles")
    for i, v in enumerate(counts.values):
        ax.text(i, v + 50, f"{v:,}", ha="center", fontweight="bold")
    ax.grid(axis="y", alpha=0.35)
    save(fig, "01_movies_vs_tv.png")

    # 2. Yearly additions
    fig, ax = plt.subplots(figsize=(9, 4))
    yearly = df.groupby("year_added").size()
    ax.plot(yearly.index, yearly.values, marker="o", color="#e50914", linewidth=2.2)
    ax.fill_between(yearly.index, yearly.values, alpha=0.18, color="#e50914")
    ax.set_title("Titles Added Each Year", fontweight="bold", color="#ffffff")
    ax.set_xlabel("Year Added")
    ax.set_ylabel("Number of Titles")
    ax.grid(alpha=0.3)
    save(fig, "02_titles_added_per_year.png")

    # 3. Top 10 countries
    fig, ax = plt.subplots(figsize=(8, 5))
    top10 = valid_names(df["country"]).value_counts().head(10)[::-1]
    ax.barh(top10.index, top10.values, color="#f97316")
    ax.set_title("Top 10 Producing Countries", fontweight="bold", color="#ffffff")
    ax.set_xlabel("Titles")
    ax.grid(axis="x", alpha=0.3)
    save(fig, "03_top_10_countries.png")

    # 4. Top 10 genres
    fig, ax = plt.subplots(figsize=(8, 5))
    topg = valid_names(df["listed_in"]).value_counts().head(10)[::-1]
    ax.barh(topg.index, topg.values, color="#a855f7")
    ax.set_title("Top 10 Genres", fontweight="bold", color="#ffffff")
    ax.set_xlabel("Titles")
    ax.grid(axis="x", alpha=0.3)
    save(fig, "04_top_10_genres.png")

    # 5. Rating distribution (top 10)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    r = df["rating"].value_counts().head(10)[::-1]
    ax.barh(r.index, r.values, color="#22c55e")
    ax.set_title("Rating Distribution (Top 10)", fontweight="bold", color="#ffffff")
    ax.set_xlabel("Titles")
    ax.grid(axis="x", alpha=0.3)
    save(fig, "05_rating_distribution.png")

    # 6. Movie vs TV by year (stacked)
    fig, ax = plt.subplots(figsize=(9, 4))
    piv = df.pivot_table(index="year_added", columns="type", values="show_id",
                         aggfunc="count", fill_value=0)
    ax.bar(piv.index, piv.get("Movie", 0), color="#e50914", label="Movie")
    ax.bar(piv.index, piv.get("TV Show", 0), bottom=piv.get("Movie", 0),
           color="#38bdf8", label="TV Show")
    ax.set_title("Movie vs TV Additions by Year", fontweight="bold", color="#ffffff")
    ax.set_xlabel("Year Added")
    ax.set_ylabel("Titles")
    ax.legend(facecolor="#1e293b", edgecolor="#475569", labelcolor="#f8fafc")
    ax.grid(axis="y", alpha=0.3)
    save(fig, "06_movie_tv_trend.png")

    if verbose:
        print_header("PRO 12 -- VISUAL CHARTS GENERATED")
        for p in made:
            print(col("green", f"  [OK] {p}"))
    return made


# ---------------------------------------------------------------------------
# HTML Dashboard Report
# ---------------------------------------------------------------------------
def generate_html_report(raw, df, verbose=True):
    ensure_pro_dirs()
    charts = generate_charts(df, verbose=False)
    embed = {}
    for p in charts:
        with open(p, "rb") as f:
            embed[os.path.basename(p)] = base64.b64encode(f.read()).decode("ascii")

    def img(name, title):
        return (f'<div class="card"><h3>{title}</h3>'
                f'<img src="data:image/png;base64,{embed[name]}" alt="{title}"></div>')

    def table_from(headers, rows):
        th = "".join(f"<th>{h}</th>" for h in headers)
        tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
        return f'<table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'

    countries = valid_names(df["country"])
    genres = valid_names(df["listed_in"])
    yearly = df.groupby("year_added").size().sort_index()
    top10 = countries.value_counts().head(10)
    top5 = genres.value_counts().head(5)
    ratings = df["rating"].value_counts()
    movies = int((df["type"] == "Movie").sum())
    tv = int((df["type"] == "TV Show").sum())
    movies_df = df[df["type"] == "Movie"]
    shows_df = df[df["type"] == "TV Show"]

    kpis = [
        ("Records After Cleaning", f"{len(df):,}"),
        ("Movies", f"{movies:,} ({pct(movies, len(df)):.1f}%)"),
        ("TV Shows", f"{tv:,} ({pct(tv, len(df)):.1f}%)"),
        ("Unique Countries", f"{countries.nunique():,}"),
        ("Unique Genres", f"{genres.nunique():,}"),
        ("Peak Addition Year", f"{int(yearly.idxmax())} ({int(yearly.max()):,})"),
        ("Mean Release Year", f"{df['release_year'].mean():.2f}"),
        ("Mean Movie Duration", f"{movies_df['duration_value'].mean():.1f} min"),
    ]
    kpi_html = "".join(f'<div class="kpi"><span>{k}</span><strong>{v}</strong></div>'
                       for k, v in kpis)

    country_rows = [[str(i), c, f"{int(n):,}"] for i, (c, n) in enumerate(top10.items(), 1)]
    genre_rows = [[str(i), g, f"{int(n):,}"] for i, (g, n) in enumerate(top5.items(), 1)]
    rating_rows = [[str(r), f"{int(n):,}", f"{pct(int(n), len(df)):.2f}%"]
                   for r, n in ratings.head(10).items()]

    html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Netflix Content Explorer - Pro Dashboard</title>
<style>
  *{{box-sizing:border-box}}
  body{{margin:0;font-family:'Segoe UI',system-ui,-apple-system,sans-serif;background:#0b1120;color:#e2e8f0}}
  header{{background:linear-gradient(120deg,#e50914,#7f1d1d);padding:38px 28px}}
  header h1{{margin:0;font-size:30px;letter-spacing:.5px}} header p{{margin:8px 0 0;opacity:.92}}
  main{{max-width:1180px;margin:auto;padding:26px}}
  h2{{color:#f8fafc;border-left:4px solid #e50914;padding-left:12px;margin-top:36px}}
  .kpis{{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px}}
  .kpi{{background:#1e293b;border:1px solid #334155;border-radius:12px;padding:16px}}
  .kpi span{{display:block;font-size:12px;color:#94a3b8;text-transform:uppercase;letter-spacing:.6px}}
  .kpi strong{{display:block;font-size:24px;color:#f8fafc;margin-top:6px}}
  .grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(430px,1fr));gap:18px;margin-top:20px}}
  .card{{background:#1e293b;border:1px solid #334155;border-radius:12px;padding:16px}}
  .card h3{{margin:0 0 12px;font-size:15px;color:#f1f5f9}}
  .card img{{width:100%;height:auto;border-radius:8px;display:block}}
  table{{width:100%;border-collapse:collapse;font-size:13px}}
  th,td{{padding:8px 10px;text-align:left;border-bottom:1px solid #334155}}
  th{{color:#94a3b8;text-transform:uppercase;font-size:11px;letter-spacing:.5px}}
  tr:hover td{{background:#263449}}
  .insights{{background:#132238;border:1px solid #334155;border-radius:12px;padding:18px 22px;margin-top:18px}}
  .insights li{{margin:10px 0;line-height:1.6}}
  footer{{text-align:center;color:#64748b;padding:26px;font-size:12px}}
</style></head><body>
<header><h1>NETFLIX CONTENT EXPLORER</h1>
<p>Pro Analytics Dashboard &bull; Generated {pd.Timestamp.now():%Y-%m-%d %H:%M:%S} &bull; Source: netflix_titles.csv</p></header>
<main>
<h2>Executive Summary</h2>
<div class="kpis">{kpi_html}</div>
<h2>Visual Analytics</h2>
<div class="grid">
  {img('01_movies_vs_tv.png','Movies vs TV Shows')}
  {img('02_titles_added_per_year.png','Titles Added Each Year')}
  {img('03_top_10_countries.png','Top 10 Producing Countries')}
  {img('04_top_10_genres.png','Top 10 Genres')}
  {img('05_rating_distribution.png','Rating Distribution (Top 10)')}
  {img('06_movie_tv_trend.png','Movie vs TV Additions by Year')}
</div>
<h2>Ranked Tables</h2>
<div class="grid">
  <div class="card"><h3>Top 10 Producing Countries</h3>{table_from(['Rank','Country','Titles'],country_rows)}</div>
  <div class="card"><h3>Top 5 Genres</h3>{table_from(['Rank','Genre','Titles'],genre_rows)}</div>
  <div class="card"><h3>Rating Distribution (Top 10)</h3>{table_from(['Rating','Count','Share'],rating_rows)}</div>
  <div class="card"><h3>Data Cleaning Summary</h3>{table_from(['Check','Value'],[
      ['Raw records',f'{len(raw):,}'],['Rows dropped (missing date_added)',f'{df.attrs.get("rows_dropped_date_added",0):,}'],
      ['Date parse failures',f'{df.attrs.get("parse_failures",0):,}'],['Records remaining',f'{len(df):,}'],
      ['Missing country/director/cast/rating','0 / 0 / 0 / 0']])}</div>
</div>
<h2>Three Key Insights</h2>
<div class="insights"><ol>
  <li><strong>Movies dominate the catalogue:</strong> {movies:,} movies ({pct(movies,len(df)):.2f}%) compared with {tv:,} TV shows ({pct(tv,len(df)):.2f}%). Netflix's catalogue is movie-heavy, while TV shows form a substantial and strategically important share.</li>
  <li><strong>Catalogue additions peaked in {int(yearly.idxmax())}:</strong> {int(yearly.max()):,} titles were added that year, up from {int(yearly.loc[2008]):,} in 2008, showing rapid expansion through 2017-2020; the 2021 count ({int(yearly.loc[2021]):,}) reflects this dataset snapshot's coverage.</li>
  <li><strong>{top10.index[0]} leads global production:</strong> {int(top10.iloc[0]):,} titles, followed by {top10.index[1]} ({int(top10.iloc[1]):,}) and {top10.index[2]} ({int(top10.iloc[2]):,}). Across {countries.nunique()} unique countries, the catalogue demonstrates broad international reach.</li>
</ol></div>
</main>
<footer>Netflix Content Explorer - Pro Edition | Pandas + NumPy + Matplotlib | Data: Kaggle Netflix Movies and TV Shows</footer>
</body></html>"""
    with open(HTML_REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(html)
    if verbose:
        print_header("PRO 13 -- HTML DASHBOARD REPORT")
        print(col("green", f"  [OK] {HTML_REPORT_PATH}"))
        print("  Open this file in any browser (VS Code: right-click -> Open with Live Server, or double-click).")
    return HTML_REPORT_PATH


def export_all(df):
    print_header("PRO 14 -- EXPORT CLEANED DATA & SUMMARY TABLES")
    export_csv(df.drop(columns=["date_added_parsed"]), "cleaned_netflix_titles.csv")
    summary_frames = {
        "summary_type.csv": df["type"].value_counts().rename_axis("type").reset_index(name="count"),
        "summary_year_added.csv": df.groupby("year_added").size().rename("count").reset_index(),
        "summary_countries.csv": valid_names(df["country"]).value_counts().rename_axis("country").reset_index(name="count"),
        "summary_genres.csv": valid_names(df["listed_in"]).value_counts().rename_axis("genre").reset_index(name="count"),
        "summary_ratings.csv": df["rating"].value_counts().rename_axis("rating").reset_index(name="count"),
    }
    for name, frame in summary_frames.items():
        export_csv(frame, name)


def display_pro_menu():
    print("\n================ PRO ANALYTICS SUITE ================")
    print(" 1. Executive KPI Dashboard")
    print(" 2. Data Quality Audit (Before vs After)")
    print(" 3. Movie vs TV Trend by Year Added")
    print(" 4. Genre x Type Cross-Analysis")
    print(" 5. Rating x Type Cross-Analysis")
    print(" 6. Top Directors & Cast Members")
    print(" 7. Duration Analytics")
    print(" 8. Country Deep-Dive Explorer")
    print(" 9. Monthly Addition Seasonality")
    print("10. Multi-Filter Smart Search")
    print("11. Content Recommender (Overlap Scoring)")
    print("12. Generate Visual Charts (6 PNGs)")
    print("13. Generate HTML Dashboard Report")
    print("14. Export Cleaned Data & Summary Tables")
    print("15. Quit")
    print("====================================================")


PRO_ACTIONS = {
    "1": lambda r, d: kpi_dashboard(r, d),
    "2": lambda r, d: data_quality_audit(r, d),
    "3": lambda r, d: movie_tv_trend(d),
    "4": lambda r, d: genre_type_cross(d),
    "5": lambda r, d: rating_type_cross(d),
    "6": lambda r, d: top_people(d),
    "7": lambda r, d: duration_analytics(d),
    "8": lambda r, d: country_deep_dive(d),
    "9": lambda r, d: seasonality(d),
    "10": lambda r, d: smart_search(d),
    "11": lambda r, d: recommender(d),
    "12": lambda r, d: generate_charts(d),
    "13": lambda r, d: generate_html_report(r, d),
    "14": lambda r, d: export_all(d),
}


def run_pro_menu(raw, df):
    while True:
        display_pro_menu()
        c = safe_input(col("cyan", "Enter your choice (15 or 0 to quit): ")).strip()
        if c in PRO_ACTIONS:
            PRO_ACTIONS[c](raw, df)
            pause()
        elif c in ("15", "0", "q", "Q"):
            print(col("green", "\n  [OK] Pro Suite closed. Goodbye!"))
            break
        else:
            print(col("red", f"\n  [X] Invalid choice: '{c}'. Enter 1-15 (or 0 to quit)."))


def run_all(raw, df):
    """Non-interactive: run every Pro module with realistic demo inputs."""
    global safe_input
    answers = iter([
        "India",                         # PRO 08 country deep-dive
        "love", "Movie", "", "", "", "", "",       # PRO 10 smart search (7 prompts)
        "Stranger Things",               # PRO 11 recommender
    ])
    real = safe_input

    def demo_input(prompt=""):
        try:
            v = next(answers)
        except StopIteration:
            v = ""
        print(prompt + v)
        return v

    safe_input = demo_input
    try:
        for k in ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11"]:
            PRO_ACTIONS[k](raw, df)
    finally:
        safe_input = real
    generate_charts(df)
    generate_html_report(raw, df)
    export_all(df)
    print_header("END OF PRO SUITE DEMONSTRATION")


def main():
    banner("NETFLIX CONTENT EXPLORER - PRO SUITE",
           "Advanced Analytics | Charts | HTML Dashboard | Exports")
    raw = load_dataset(DATASET_PATH)
    df = clean_dataset(raw)
    print(col("green", f"  [OK] Ready: {len(raw):,} raw -> {len(df):,} cleaned records"))
    if "--all" in sys.argv:
        run_all(raw, df)
    else:
        run_pro_menu(raw, df)


if __name__ == "__main__":
    main()

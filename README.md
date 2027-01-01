# Netflix-Content-Explorer
A Python-based Netflix Content Analytics Dashboard that analyses movies and TV shows using Pandas, NumPy and Matplotlib, providing insights into genres, countries, ratings, yearly additions and content distribution.

Python-Based Data Analysis and Visualization Project

1. Project Overview

Netflix Content Explorer is a Python-based project developed to analyze and explore Netflix Movies and TV Shows data. It uses Python libraries to perform data cleaning, statistical analysis, data visualization and content exploration.

The project provides a menu-driven interface and advanced analytical features to understand Netflix content based on genres, countries, ratings, release years and content types.

2. Problem Statement

Netflix contains a large collection of movies and television shows. Analyzing this information manually is difficult and time-consuming.

This project provides an automated solution to process, analyze and visualize Netflix data using Python.

3. Objectives

- Analyze Netflix movies and TV shows.
- Identify top content-producing countries.
- Analyze popular genres and ratings.
- Study yearly content additions.
- Perform statistical analysis.
- Generate charts and analytical reports.
- Provide keyword-based content search.

4. Technologies Used

- Python – Main programming language.
- Pandas – Data cleaning and manipulation.
- NumPy – Statistical calculations.
- Matplotlib – Data visualization.
- Jupyter Notebook – Interactive analysis.
- Visual Studio Code – Development environment.
- HTML – Dashboard presentation.

5. Dataset Information

Dataset: Netflix Movies and TV Shows

Source: Kaggle

Dataset Link: https://www.kaggle.com/datasets/shivamb/netflix-shows

- Original records: 7,787
- Records after cleaning: 7,777
- Total columns: 12

6. Project Folder Structure

Netflix_Content_Explorer/
│
├── dataset/
│   └── netflix_titles.csv
│
├── notebooks/
│   └── netflix_analysis.ipynb
│
├── output/
│   ├── charts/
│   ├── screenshots/
│   ├── exports/
│   ├── analysis_results.txt
│   ├── sample_run.txt
│   ├── demo_run.txt
│   └── pro_suite_run.txt
│
├── reports/
│   ├── Netflix_Pro_Dashboard.html
│   └── PROJECT_REPORT.md
│
├── netflix_explorer.py
├── advanced_suite.py
├── run_project.bat
├── requirements.txt
├── README.md
├── PRO_FEATURES_GUIDE.md
└── STEP_BY_STEP_VS_CODE_GUIDE.md

7. Main Features

1. Movies vs TV Shows Analysis.
2. Yearly Content Addition Analysis.
3. Top 10 Content-Producing Countries.
4. Top 5 Popular Genres.
5. Rating Distribution Analysis.
6. Oldest and Newest Release Years.
7. Keyword-Based Content Search.
8. Year-Based Content Search.
9. Unique Countries Analysis.
10. Statistical Analysis Using NumPy.

8. Advanced Features

- Executive KPI Dashboard.
- Data Quality Audit.
- Movie and TV Show Trend Analysis.
- Genre and Rating Analysis.
- Director and Cast Analysis.
- Duration Analysis.
- Country-Wise Analysis.
- Smart Search with Multiple Filters.
- Rule-Based Content Recommendations.
- CSV Data Export.
- HTML Dashboard Generation.

9. Data Cleaning and Preprocessing

The project uses Pandas to clean and prepare the dataset.

- Handles missing values.
- Removes records with missing date-added information.
- Converts date values into proper date format.
- Extracts year information.
- Checks data quality after preprocessing.

After cleaning, the dataset contains 7,777 records.

10. Data Visualization

Matplotlib is used to generate charts for:

- Movies vs TV Shows.
- Titles Added Per Year.
- Top 10 Countries.
- Top 10 Genres.
- Rating Distribution.
- Movie vs TV Show Trends.

11. Project Results

Some important findings from the analysis:

Analysis| Result
Cleaned records| 7,777
Movies| 5,377
TV Shows| 2,400
Movie percentage| 69.14%
TV Show percentage| 30.86%
Top country| United States
Most common rating| TV-MA
Unique named countries| 117

12. How to Run the Project

Step 1: Clone the repository.

git clone YOUR_GITHUB_REPOSITORY_LINK

Step 2: Open the project folder.

cd Netflix_Content_Explorer

Step 3: Install the required libraries.

pip install -r requirements.txt

Step 4: Run the main application.

python netflix_explorer.py

Step 5: Run the advanced analytics.

python advanced_suite.py

Step 6: Open the HTML dashboard.

Open "reports/Netflix_Pro_Dashboard.html" in your browser.

13. Requirements

pandas>=1.5
numpy>=1.23
matplotlib>=3.6
jupyter>=1.0

14. Future Enhancements

- Develop a web-based interactive dashboard.
- Add more visualization features.
- Integrate updated Netflix datasets.
- Improve content recommendation features.
- Add automated testing.

15. Conclusion

Netflix Content Explorer demonstrates the practical use of Python programming, data cleaning, statistical analysis and data visualization.

The project transforms raw Netflix data into meaningful information through analytical operations, visual charts, CSV exports and an HTML dashboard.

It provides practical experience in Python programming and real-world data analysis.

---

Project Name: Netflix Content Explorer – Pro Edition

Project Type: Minor Project

Domain: Python Programming and Data Analysis

Programming Language: Python

Development Tool: Visual Studio Code

Dataset Source: Kaggle

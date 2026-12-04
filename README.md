# Student Academic Performance Analysis

A data analysis and web development project that explores student academic performance using Python, SQL, and interactive visualizations.

## Project Overview

This project analyzes student academic records to identify patterns related to final grades, study time, previous failures, and absences.

The results are presented through a Flask-based website with dashboards, charts, student records, and SQL insights.

## Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SQLite and SQL
- Flask
- HTML and CSS
- JavaScript and Chart.js

## Dataset

**Source:** UCI Machine Learning Repository – Student Performance Dataset

**Dataset used:** Mathematics student records (`student-mat.csv`)

**Original records:** 395 students

**Total columns:** 33

Dataset source: https://archive.ics.uci.edu/dataset/320/student+performance

## Project Features

- Data exploration and cleaning
- Missing-value and duplicate checking
- Outlier investigation
- Student performance analysis
- Five data visualizations
- SQLite database with SQL queries
- Flask-based web application
- Interactive dashboard
- Student records with search
- SQL-based performance insights

## Key Analysis Results

- Total students: 395
- Average final grade: 10.42 / 20
- Passed students: 265
- Failed students: 130
- Pass percentage: 67.09%

**Passing criteria:** A final grade (G3) of 10 or above out of 20 is considered a pass for this project.

## How to Run the Project

### 1. Install Python

Install Python 3 and make sure it is available in your terminal.

### 2. Install the required libraries

```bash
python -m pip install -r requirements.txt
```

### 3. Run data preprocessing

```bash
python preprocessing.py
```

### 4. Perform data analysis

```bash
python analysis.py
```

### 5. Generate visualizations

```bash
python visualizations.py
```

### 6. Create the SQLite database

```bash
python create_database.py
```

### 7. Run SQL queries

```bash
python run_queries.py
```

### 8. Start the web application

```bash
python app.py
```

Open this address in your browser:

http://127.0.0.1:5000

## Project Structure

```text
Student-Performance-Analysis/
│
├── app.py
├── analysis.py
├── preprocessing.py
├── visualizations.py
├── create_database.py
├── run_queries.py
├── queries.sql
├── requirements.txt
├── README.md
│
├── data/
│   ├── student-mat.csv
│   ├── cleaned_student_data.csv
│   └── analysis_summary.csv
│
├── database/
│   └── student_performance.db
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── charts/
│   └── charts.js
│
└── templates/
    ├── base.html
    ├── index.html
    ├── dashboard.html
    ├── students.html
    └── insights.html
```

## Important Note

The findings describe patterns and relationships in the available dataset. They do not prove that one factor causes a change in student performance.

This project is developed for academic and educational purposes.
## Team Members

1. Rama Nikhita
2. Sunandini
3. Kanam Chandu
4. Mineesh

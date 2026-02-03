# Students Performance Analysis

## Project Overview

This project analyzes student exam performance data to extract insights about:

* Scores by gender
* Scores by race/ethnicity
* Correlation between study hours, test preparation, and scores
* Visualization of top performing students

An interactive dashboard was created using **Dash** and **Plotly** to explore these insights dynamically.

## Dataset

The dataset contains 1000 entries with the following columns:

* `gender`: Student gender (male/female)
* `race/ethnicity`: Group of student (A–E)
* `parental level of education`: Education level of parents
* `lunch`: Standard or free/reduced lunch
* `test preparation course`: Completed or none
* `math score`: Math exam score
* `reading score`: Reading exam score
* `writing score`: Writing exam score

Source: [Kaggle Students Performance Dataset](https://www.kaggle.com/datasets/spscientist/students-performance-in-exams)

## Features

* Data cleaning and preprocessing using **pandas** and **numpy**.
* Exploratory data analysis with **matplotlib** and **seaborn**.
* Interactive dashboard using **Dash**, **Plotly**, and **Dash Bootstrap Components**.
* Filters for gender, race/ethnicity, parental education, lunch type, and test preparation course.
* Visualization includes boxplots, histograms, and scatter plots.

## Installation

1. Clone the repository.
2. Create a virtual environment and activate it:

```bash
python -m venv student_env
student_env\Scripts\activate  # Windows
source student_env/bin/activate  # macOS/Linux
```

3. Install the required libraries:

```bash
pip install -r requirements.txt
```

## Running the Dashboard

Run the following command in your terminal:

```bash
python app.py
```

Open your browser at `http://127.0.0.1:8050` to view the dashboard.

## File Structure

```
students-performance-analysis/
├── app.py                 # Main Dash app
├── data/
│   └── students.csv       # Dataset
├── notebooks/
│   └── analysis.ipynb     # EDA and preprocessing
├── requirements.txt       # Python dependencies
└── README.md              # Project description
```

## Dependencies

* pandas
* numpy
* matplotlib
* seaborn
* plotly
* dash
* dash-bootstrap-components
* jupyter
* scikit-learn

## Author

Randa Hamada El Nagar (Machine Learning Engineer)

## License

This project is licensed under the MIT License.

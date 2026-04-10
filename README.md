# Titanic Dataset - Exploratory Data Analysis

## Project Overview
This project performs an end-to-end Exploratory Data Analysis (EDA) on the Titanic dataset. It employs statistical analysis and visualizations to uncover patterns, trends, correlations, and anomalies regarding the passengers and their survival rates.

## Dataset Description
The Titanic dataset contains demographic and traveling details of the passengers on board the Titanic. The key features include:
- **PassengerId**: Unique identifier for each passenger
- **Survived**: Survival status (0 = No, 1 = Yes)
- **Pclass**: Ticket class (1 = 1st, 2 = 2nd, 3 = 3rd)
- **Name**: Name of the passenger
- **Sex**: Sex of the passenger
- **Age**: Age in years
- **SibSp**: Number of siblings/spouses aboard the Titanic
- **Parch**: Number of parents/children aboard the Titanic
- **Ticket**: Ticket number
- **Fare**: Passenger fare
- **Cabin**: Cabin number
- **Embarked**: Port of Embarkation (C = Cherbourg, Q = Queenstown, S = Southampton)

## Tools Used
- **Python**: Core programming language.
- **Pandas**: Used for data ingestion, cleaning, and preprocessing.
- **NumPy**: Used for numerical computations.
- **Matplotlib & Seaborn**: Used for static, professional data visualization.
- **Jupyter Notebook**: Used for interactive, presentation-ready analysis.

## Steps Performed
1. **Data Ingestion**: Loaded the dataset using Pandas and validated its structure.
2. **Data Cleaning**: Imputed missing values (median for numerical, mode/“Unknown” for categorical), removed duplicates, and corrected inconsistent datatypes.
3. **Descriptive Statistics**: Computed mean, median, standard deviation, and variance.
4. **Univariate Analysis**: Generated histograms and boxplots for numeric features to detect outliers and evaluate distribution spread.
5. **Bivariate & Multivariate Analysis**: Constructed a correlation matrix heatmap and pairplots to identify relationships and multicollinearity among variables.
6. **Insight Generation**: Extracted actionable insights regarding the survival chances based on demographics and ticket class.

## Running the Pipeline
You can run the end-to-end analysis pipeline using:
```bash
pip install -r requirements.txt
python main.py
```
This script populates the `outputs/` directory with clean data, structured insights, and diverse plots.

You can also view the Jupyter Notebook at `notebooks/eda_titanic.ipynb`.

# Titanic EDA Insights Report

## 1. Descriptive Statistics Overview
The dataset contains a variety of numeric features. Below is the statistical summary of key features:

```markdown
|             |   count |       mean |        std |   min |      25% |      50% |   75% |     max |   median |   skewness |
|:------------|--------:|-----------:|-----------:|------:|---------:|---------:|------:|--------:|---------:|-----------:|
| PassengerId |     891 | 446        | 257.354    |  1    | 223.5    | 446      | 668.5 | 891     | 446      |   0        |
| Survived    |     891 |   0.383838 |   0.486592 |  0    |   0      |   0      |   1   |   1     |   0      |   0.478523 |
| Pclass      |     891 |   2.30864  |   0.836071 |  1    |   2      |   3      |   3   |   3     |   3      |  -0.630548 |
| Age         |     714 |  29.6991   |  14.5265   |  0.42 |  20.125  |  28      |  38   |  80     |  28      |   0.389108 |
| SibSp       |     891 |   0.523008 |   1.10274  |  0    |   0      |   0      |   1   |   8     |   0      |   3.69535  |
| Parch       |     891 |   0.381594 |   0.806057 |  0    |   0      |   0      |   0   |   6     |   0      |   2.74912  |
| Fare        |     891 |  32.2042   |  49.6934   |  0    |   7.9104 |  14.4542 |  31   | 512.329 |  14.4542 |   4.78732  |
```

## 2. Key Findings & Extracted Insights

### Demographics and Survival
- **Age Distribution**: Most passengers are between 20-30 years old. Missing age values were imputed using the median, preserving the shape without extreme bias.
- **Gender & Class Impact**: The pairplots and correlation maps (viewable in the `plots/` directory) suggest gender and ticket class are primary drivers of survival. 
  - Females had a much higher survival probability compared to males.
  - 1st class passengers survived at a substantially higher rate than 3rd class passengers.

### Fares and Anomalies
- The fare distribution is heavily right-skewed, showing that the majority of tickets were relatively inexpensive, while a few premium tickets were exceptionally high (potential outliers visible in the boxplots).
- **Multicollinearity Risks**: `Pclass` and `Fare` show negative correlation since higher classes (1) correspond to higher fares, which is expected. `SibSp` and `Parch` show weak-to-moderate positive correlation as families travel together.

### Missing Data Anomalies
- **Cabin Column**: An overwhelming majority of `Cabin` data was missing. Instead of dropping it entirely, it was categorized as "Unknown", which itself could be interpreted as a class feature (those without cabins might represent lower-tier accommodations).

## 3. Conclusion
The most significant factors influencing survival are `Pclass` (socio-economic status) and `Sex`. Features like `Fare` also show differentiation but are highly confounding with `Pclass`. Future modelling should strongly weigh these categorical markers and potentially bucket `Age` and `Fare` to minimize the impact of skewed outliers.

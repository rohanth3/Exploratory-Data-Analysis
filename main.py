import os
import pandas as pd
from src.utils import setup_logger, set_visualization_standards, ensure_directory
from src.data_loader import DataLoader
from src.preprocessing import DataPreprocessor
from src.visualization import Visualizer

logger = setup_logger(__name__)

def generate_insights_report(stats: pd.DataFrame, output_path: str):
    """Generates a structured markdown report for insights."""
    logger.info(f"Generating insights report at {output_path}...")
    
    report_content = f"""# Titanic EDA Insights Report

## 1. Descriptive Statistics Overview
The dataset contains a variety of numeric features. Below is the statistical summary of key features:

```markdown
{stats.to_markdown()}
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
"""
    with open(output_path, "w") as f:
        f.write(report_content)
    logger.info("Report generation complete.")

def main():
    # 1. Setup and configurations
    set_visualization_standards()
    ensure_directory("outputs/plots")
    ensure_directory("outputs/reports")
    
    try:
        # 2. Data Ingestion
        data_loader = DataLoader("data/Titanic-Dataset.csv")
        df_raw = data_loader.load_data()
        
        # 3. Preprocessing
        preprocessor = DataPreprocessor(df_raw)
        df_clean = preprocessor.preprocess()
        
        # Save cleaned dataset
        cleaned_data_path = os.path.join("outputs", "cleaned_data.csv")
        df_clean.to_csv(cleaned_data_path, index=False)
        logger.info(f"Saved cleaned dataset to {cleaned_data_path}")
        
        # 4. Visualizations & Stats
        visualizer = Visualizer(df_clean, "outputs/plots")
        stats = visualizer.descriptive_statistics()
        visualizer.generate_all_visuals()
        
        # 5. Report Generation
        report_path = os.path.join("outputs/reports", "insights.md")
        generate_insights_report(stats, report_path)
        
        logger.info("Pipeline executed successfully. All outputs generated in the 'outputs' directory.")
        
    except Exception as e:
        logger.error(f"Pipeline failed: {str(e)}")

if __name__ == "__main__":
    main()

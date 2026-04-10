import pandas as pd
from src.utils import setup_logger

logger = setup_logger(__name__)

class DataPreprocessor:
    def __init__(self, df: pd.DataFrame):
        # working on a copy to avoid SettingWithCopy warnings
        self.df = df.copy()

    def handle_missing_values(self):
        """Imputes missing values."""
        logger.info("Handling missing values...")
        
        # Numeric columns -> median
        numeric_cols = self.df.select_dtypes(include=['number']).columns
        for col in numeric_cols:
            if self.df[col].isnull().sum() > 0:
                median_val = self.df[col].median()
                self.df[col].fillna(median_val, inplace=True)
                logger.info(f"Imputed missing values in '{col}' with median: {median_val}")
        
        # Categorical columns -> mode or "Unknown"
        categorical_cols = self.df.select_dtypes(include=['object', 'category']).columns
        for col in categorical_cols:
            if self.df[col].isnull().sum() > 0:
                if col == 'Cabin':
                    # Cabin has too many missing, "Unknown" makes more sense
                    self.df[col].fillna('Unknown', inplace=True)
                    logger.info("Imputed missing values in 'Cabin' with 'Unknown'")
                else:
                    mode_val = self.df[col].mode()[0]
                    self.df[col].fillna(mode_val, inplace=True)
                    logger.info(f"Imputed missing values in '{col}' with mode: {mode_val}")

    def remove_duplicates(self):
        """Removes duplicate rows."""
        initial_shape = self.df.shape[0]
        self.df.drop_duplicates(inplace=True)
        final_shape = self.df.shape[0]
        if initial_shape != final_shape:
            logger.info(f"Removed {initial_shape - final_shape} duplicate rows.")

    def fix_datatypes(self):
        """Fixes inconsistent datatypes if necessary."""
        logger.info("Checking and fixing datatypes...")
        # Ensure correct datatypes
        if 'Survived' in self.df.columns:
            self.df['Survived'] = self.df['Survived'].astype('int')
        if 'Pclass' in self.df.columns:
            self.df['Pclass'] = self.df['Pclass'].astype('int')
        
    def preprocess(self) -> pd.DataFrame:
        """Runs the entire preprocessing pipeline."""
        self.handle_missing_values()
        self.remove_duplicates()
        self.fix_datatypes()
        logger.info("Preprocessing complete.")
        return self.df

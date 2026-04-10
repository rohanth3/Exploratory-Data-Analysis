import pandas as pd
from typing import Tuple
from src.utils import setup_logger

logger = setup_logger(__name__)

class DataLoader:
    def __init__(self, filepath: str):
        self.filepath = filepath

    def load_data(self) -> pd.DataFrame:
        """Loads dataset and validates basic structure."""
        try:
            logger.info(f"Loading dataset from {self.filepath}")
            df = pd.read_csv(self.filepath)
            self._print_summary(df)
            return df
        except FileNotFoundError:
            logger.error(f"File not found: {self.filepath}")
            raise
        except pd.errors.EmptyDataError:
            logger.error(f"File is empty: {self.filepath}")
            raise
        except Exception as e:
            logger.error(f"Error loading dataset: {str(e)}")
            raise

    def _print_summary(self, df: pd.DataFrame):
        """Prints a summary of the dataset including shape, nan count, and dtypes."""
        logger.info(f"Dataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")
        logger.info("--- Data Types ---")
        for col, dtype in df.dtypes.items():
            logger.info(f"{col}: {dtype}")
        
        logger.info("--- Missing Values Summary ---")
        missing = df.isnull().sum()
        for col, count in missing[missing > 0].items():
            logger.info(f"{col}: {count} missing values")

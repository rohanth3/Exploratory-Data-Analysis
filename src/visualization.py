import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from src.utils import setup_logger

logger = setup_logger(__name__)

class Visualizer:
    def __init__(self, df: pd.DataFrame, output_dir: str = "outputs/plots"):
        self.df = df
        self.output_dir = output_dir

    def descriptive_statistics(self) -> pd.DataFrame:
        """Returns descriptive statistics (mean, median, std, min, max)."""
        logger.info("Computing descriptive statistics...")
        stats = self.df.describe().T
        stats['median'] = self.df.select_dtypes(include='number').median()
        stats['skewness'] = self.df.select_dtypes(include='number').skew()
        return stats

    def plot_histograms(self):
        """Generates histograms for all numeric features."""
        logger.info("Generating histograms...")
        numeric_cols = self.df.select_dtypes(include=['number']).columns
        
        for col in numeric_cols:
            plt.figure()
            sns.histplot(self.df[col], kde=True, bins=30, color='skyblue')
            plt.title(f'Distribution of {col}', pad=15)
            plt.xlabel(col)
            plt.ylabel('Frequency')
            plt.tight_layout()
            plt.savefig(os.path.join(self.output_dir, f'hist_{col}.png'))
            plt.close()
            
    def plot_boxplots(self):
        """Generates boxplots to detect outliers."""
        logger.info("Generating boxplots...")
        numeric_cols = self.df.select_dtypes(include=['number']).columns
        
        for col in numeric_cols:
            # We skip 'PassengerId' as it's not useful to check outliers
            if col == 'PassengerId': continue
            
            plt.figure()
            sns.boxplot(x=self.df[col], color='lightgreen')
            plt.title(f'Boxplot of {col}', pad=15)
            plt.xlabel(col)
            plt.tight_layout()
            plt.savefig(os.path.join(self.output_dir, f'box_{col}.png'))
            plt.close()

    def plot_correlation_matrix(self):
        """Generates correlation matrix heatmap."""
        logger.info("Generating correlation matrix heatmap...")
        plt.figure(figsize=(10, 8))
        numeric_df = self.df.select_dtypes(include=['number'])
        # Drop irrelevant columns for correlation if they exist
        if 'PassengerId' in numeric_df.columns:
            numeric_df = numeric_df.drop('PassengerId', axis=1)
            
        corr = numeric_df.corr()
        mask = pd.np.triu(pd.np.ones_like(corr, dtype=bool)) if hasattr(pd, "np") else None # safe check
        sns.heatmap(corr, annot=True, fmt=".2f", cmap='coolwarm', linewidths=0.5, vmin=-1, vmax=1)
        plt.title('Correlation Matrix', pad=15)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'correlation_matrix.png'))
        plt.close()

    def plot_pairplot(self):
        """Creates pairplot for key features."""
        logger.info("Generating pairplot...")
        key_features = ['Survived', 'Pclass', 'Age', 'Fare', 'SibSp', 'Parch']
        # Filter only existing columns
        key_features = [col for col in key_features if col in self.df.columns]
        
        if len(key_features) > 1:
            g = sns.pairplot(self.df[key_features], hue='Survived', diag_kind='kde', palette='husl')
            g.fig.suptitle('Pairplot of Key Features', y=1.02)
            plt.savefig(os.path.join(self.output_dir, 'pairplot.png'))
            plt.close()

    def generate_all_visuals(self):
        """Runs the entire visualization pipeline."""
        self.plot_histograms()
        self.plot_boxplots()
        self.plot_correlation_matrix()
        self.plot_pairplot()
        logger.info("Visualization pipeline completed.")

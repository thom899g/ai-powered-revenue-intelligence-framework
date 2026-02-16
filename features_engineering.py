import pandas as pd
from typing import Dict, Any
import numpy as np

class FeatureEngineer:
    def __init__(self):
        self.config = None  # Will be set by config file
        
    def create_lag_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create lag features for time series analysis."""
        try:
            if 'date' in df.columns and 'value' in df.columns:
                # Create lags
                for lag in self.config['lags']:
                    df[f'value_{lag}'] = df['value'].shift(lag)
                
                # Drop NaN values
                df.dropna(inplace=True)
                
                return df
            else:
                raise ValueError("Required columns 'date' and 'value' not found.")
        except Exception as e:
            logger.error(f"Lag features creation failed: {str(e)}")
            raise

    def create_moving_average(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create moving average features."""
        try:
            window = self.config['moving_average_window']
            if 'value' in df.columns:
                df[f'ma_{window}'] = df['value'].rolling(window).mean()
                
                return df
            else:
                raise ValueError("Required column 'value' not found.")
        except Exception as e:
            logger.error(f"Moving average creation failed: {str(e)}")
            raise

    def encode_categorical(self, df: pd.DataFrame) -> pd.DataFrame:
        """Encode categorical variables."""
        try:
            if self.config['categorical_columns']:
                for col in self.config['categorical_columns']:
                    df[col] = pd.factorize(df[col])[0]
                
                return df
            else:
                logger.warning("No categorical columns specified.")
                return df
        except Exception as e:
            logger.error(f"Categorical encoding failed: {str(e)}")
            raise

# Example usage
if __name__ == "__main__":
    fe = FeatureEngineer()
    data = pd.DataFrame({
        'category': ['A', 'B', 'A', 'C'],
        'value': [10, 20, 30, 40]
    })
    
    transformed_data = fe.create_lag_features(data)
    transformed_data = fe.create_moving_average(transformed_data)
    transformed_data = fe.encode_categorical(transformed_data)
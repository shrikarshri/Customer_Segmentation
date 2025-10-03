"""
Data Processing Module for RFM Analytics
Handles data loading, cleaning, and preprocessing
"""

import pandas as pd
from datetime import datetime
from typing import Tuple
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """Handles all data processing operations"""
    
    @staticmethod
    def load_and_clean_data(data_path: str) -> pd.DataFrame:
        """Load and clean e-commerce transaction data"""
        logger.info(f"Loading data from: {data_path}")
        
        try:
            # Load data
            df = pd.read_csv(data_path)
            logger.info(f"Raw data loaded: {len(df)} rows")
            
            # Data cleaning and preparation
            df['Date of purchase'] = pd.to_datetime(df['Date of purchase'], format='%d-%m-%Y')
            df = df[df['Cancelled_status'] != True]  # Remove cancelled orders
            df = df[df['Price'] > 0]  # Remove negative prices
            
            logger.info(f"Clean data: {len(df)} transactions, {df['CustomerID'].nunique()} unique customers")
            return df
            
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            raise
    
    @staticmethod
    def validate_data(df: pd.DataFrame) -> bool:
        """Validate data quality and required columns"""
        required_columns = ['CustomerID', 'Date of purchase', 'InvoieNo', 'Price']
        
        missing_columns = [col for col in required_columns if col not in df.columns]
        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")
        
        if df.empty:
            raise ValueError("Dataset is empty")
        
        if df['CustomerID'].nunique() < 10:
            logger.warning("Very few unique customers in dataset")
        
        return True
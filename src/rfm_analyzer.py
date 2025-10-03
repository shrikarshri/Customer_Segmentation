"""
RFM Analysis Module
Handles RFM metric calculation and customer segmentation
"""

import pandas as pd
import numpy as np
from typing import Dict, Tuple
import logging

logger = logging.getLogger(__name__)

class RFMAnalyzer:
    """Handles RFM analysis and customer segmentation"""
    
    # Segment thresholds (configurable)
    SEGMENT_THRESHOLDS = {
        'Champions': 13,
        'Loyal_Customers': 11,
        'Potential_Loyalists': 8,
        'At_Risk': 6
    }
    
    @staticmethod
    def calculate_rfm_metrics(df: pd.DataFrame) -> pd.DataFrame:
        """Calculate RFM (Recency, Frequency, Monetary) metrics"""
        logger.info("Calculating RFM metrics...")
        
        # Set analysis date as the latest date in dataset + 1 day
        analysis_date = df['Date of purchase'].max() + pd.Timedelta(days=1)
        
        # Calculate RFM metrics
        rfm = df.groupby('CustomerID').agg({
            'Date of purchase': lambda x: (analysis_date - x.max()).days,  # Recency
            'InvoieNo': 'nunique',  # Frequency
            'Price': 'sum'  # Monetary
        }).reset_index()
        
        rfm.columns = ['CustomerID', 'Recency', 'Frequency', 'Monetary']
        
        # Calculate RFM scores (1-5 scale, 5 being the best)
        rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5,4,3,2,1])
        rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1,2,3,4,5])
        rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1,2,3,4,5])
        
        # Combine RFM scores
        rfm['RFM_Score'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
        rfm['RFM_Score_Numeric'] = rfm['R_Score'].astype(int) + rfm['F_Score'].astype(int) + rfm['M_Score'].astype(int)
        
        logger.info(f"RFM analysis completed for {len(rfm)} customers")
        return rfm
    
    @classmethod
    def segment_customers(cls, rfm_data: pd.DataFrame) -> pd.DataFrame:
        """Segment customers based on RFM scores"""
        def _segment_customer(row):
            score = row['RFM_Score_Numeric']
            if score >= cls.SEGMENT_THRESHOLDS['Champions']:
                return 'Champions'
            elif score >= cls.SEGMENT_THRESHOLDS['Loyal_Customers']:
                return 'Loyal Customers'
            elif score >= cls.SEGMENT_THRESHOLDS['Potential_Loyalists']:
                return 'Potential Loyalists'
            elif score >= cls.SEGMENT_THRESHOLDS['At_Risk']:
                return 'At Risk'
            else:
                return 'Lost Customers'
        
        rfm_data['Segment'] = rfm_data.apply(_segment_customer, axis=1)
        
        # Log segment distribution
        segment_counts = rfm_data['Segment'].value_counts()
        logger.info("Customer Segment Distribution:")
        for segment, count in segment_counts.items():
            percentage = (count / len(rfm_data)) * 100
            logger.info(f"  {segment}: {count} customers ({percentage:.1f}%)")
        
        return rfm_data
    
    @staticmethod
    def generate_rfm_summary(rfm_data: pd.DataFrame) -> Dict:
        """Generate summary statistics for RFM analysis"""
        return {
            'total_customers': len(rfm_data),
            'total_revenue': rfm_data['Monetary'].sum(),
            'avg_recency': rfm_data['Recency'].mean(),
            'avg_frequency': rfm_data['Frequency'].mean(),
            'avg_monetary': rfm_data['Monetary'].mean(),
            'segment_distribution': rfm_data['Segment'].value_counts().to_dict()
        }
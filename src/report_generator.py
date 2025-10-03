"""
Report Generator Module
Handles data summary generation and reporting
"""

import pandas as pd
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class ReportGenerator:
    """Generates comprehensive reports and summaries"""
    
    @staticmethod
    def generate_data_summary(rfm_data: pd.DataFrame, cluster_analysis: pd.DataFrame) -> str:
        """Generate comprehensive data summary for AI analysis"""
        logger.info("Generating comprehensive data summary...")
        
        # Basic statistics
        total_customers = len(rfm_data)
        total_revenue = rfm_data['Monetary'].sum()
        avg_recency = rfm_data['Recency'].mean()
        avg_frequency = rfm_data['Frequency'].mean()
        avg_monetary = rfm_data['Monetary'].mean()
        
        # Create comprehensive summary
        summary = f"""
COMPREHENSIVE CUSTOMER ANALYTICS REPORT
=====================================

DATASET OVERVIEW:
- Total Customers: {total_customers:,}
- Total Revenue: ${total_revenue:,.2f}
- Analysis Period: E-commerce transaction data
- Average Recency: {avg_recency:.1f} days
- Average Frequency: {avg_frequency:.1f} transactions
- Average Monetary Value: ${avg_monetary:,.2f}

RFM SEGMENTATION RESULTS:
"""
        
        # Add RFM segment details
        summary += ReportGenerator._generate_segment_details(rfm_data, total_customers, total_revenue)
        
        # Add cluster details
        summary += f"\n\nK-MEANS CLUSTERING RESULTS ({len(cluster_analysis)} clusters):\n"
        summary += ReportGenerator._generate_cluster_details(cluster_analysis, total_customers, total_revenue)
        
        # Add key insights
        summary += ReportGenerator._generate_key_insights(rfm_data)
        
        return summary
    
    @staticmethod
    def _generate_segment_details(rfm_data: pd.DataFrame, total_customers: int, total_revenue: float) -> str:
        """Generate detailed segment analysis"""
        segment_details = ""
        
        for segment in rfm_data['Segment'].unique():
            segment_data = rfm_data[rfm_data['Segment'] == segment]
            count = len(segment_data)
            percentage = (count / total_customers) * 100
            avg_recency = segment_data['Recency'].mean()
            avg_frequency = segment_data['Frequency'].mean()
            avg_monetary = segment_data['Monetary'].mean()
            total_value = segment_data['Monetary'].sum()
            
            segment_details += f"""
{segment.upper()}:
- Count: {count:,} customers ({percentage:.1f}%)
- Avg Recency: {avg_recency:.1f} days
- Avg Frequency: {avg_frequency:.1f} transactions
- Avg Monetary: ${avg_monetary:,.2f}
- Total Value: ${total_value:,.2f}
- Revenue Share: {(total_value/total_revenue)*100:.1f}%
"""
        
        return segment_details
    
    @staticmethod
    def _generate_cluster_details(cluster_analysis: pd.DataFrame, total_customers: int, total_revenue: float) -> str:
        """Generate detailed cluster analysis"""
        cluster_details = ""
        
        for _, cluster in cluster_analysis.iterrows():
            cluster_id = int(cluster['Cluster'])
            cluster_label = cluster.get('Cluster_Label', f'Cluster {cluster_id}')
            count = int(cluster['CustomerID_count'])
            percentage = (count / total_customers) * 100
            
            cluster_details += f"""
{cluster_label.upper()} (Cluster {cluster_id}):
- Size: {count:,} customers ({percentage:.1f}%)
- Avg Recency: {cluster['Recency_mean']:.1f} days
- Avg Frequency: {cluster['Frequency_mean']:.1f} transactions
- Avg Monetary: ${cluster['Monetary_mean']:,.2f}
- Total Revenue: ${cluster['Monetary_sum']:,.2f}
- Revenue Share: {(cluster['Monetary_sum']/total_revenue)*100:.1f}%
"""
        
        return cluster_details
    
    @staticmethod
    def _generate_key_insights(rfm_data: pd.DataFrame) -> str:
        """Generate key business insights"""
        best_segment = rfm_data.groupby('Segment')['Monetary'].sum().idxmax()
        worst_segment = rfm_data.groupby('Segment')['Monetary'].sum().idxmin()
        
        insights = f"""

KEY INSIGHTS:
- Highest Value Segment: {best_segment}
- Lowest Value Segment: {worst_segment}
- Customer Lifetime Value varies significantly across segments
- Clear segmentation patterns identified for targeted marketing
"""
        
        return insights
    
    @staticmethod
    def generate_executive_summary(rfm_data: pd.DataFrame, cluster_analysis: pd.DataFrame) -> Dict[str, Any]:
        """Generate executive summary with key metrics"""
        return {
            'total_customers': len(rfm_data),
            'total_revenue': rfm_data['Monetary'].sum(),
            'segments_created': rfm_data['Segment'].nunique(),
            'clusters_identified': rfm_data['Cluster'].nunique(),
            'top_segment': rfm_data.groupby('Segment')['Monetary'].sum().idxmax(),
            'avg_customer_value': rfm_data['Monetary'].mean(),
            'segment_distribution': rfm_data['Segment'].value_counts().to_dict()
        }
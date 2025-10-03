"""
Clustering Engine Module
Handles K-means clustering and cluster analysis
"""

import pandas as pd
import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from typing import Tuple, Dict
import logging

logger = logging.getLogger(__name__)

class ClusteringEngine:
    """Handles customer clustering operations"""
    
    def __init__(self, n_clusters: int = 5, random_state: int = 42):
        self.n_clusters = n_clusters
        self.random_state = random_state
        self.scaler = StandardScaler()
        self.kmeans = None
    
    def perform_clustering(self, rfm_data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Perform K-means clustering on RFM data"""
        logger.info(f"Performing K-means clustering with {self.n_clusters} clusters...")
        
        # Prepare data for clustering
        clustering_features = ['Recency', 'Frequency', 'Monetary']
        clustering_data = rfm_data[clustering_features].copy()
        
        # Standardize the data
        clustering_data_scaled = self.scaler.fit_transform(clustering_data)
        
        # Perform K-means clustering
        self.kmeans = KMeans(
            n_clusters=self.n_clusters, 
            random_state=self.random_state, 
            n_init=10
        )
        rfm_data['Cluster'] = self.kmeans.fit_predict(clustering_data_scaled)
        
        # Generate cluster analysis
        cluster_analysis = self._analyze_clusters(rfm_data)
        
        logger.info("Clustering completed successfully")
        self._log_cluster_distribution(rfm_data)
        
        return rfm_data, cluster_analysis
    
    def _analyze_clusters(self, rfm_data: pd.DataFrame) -> pd.DataFrame:
        """Analyze cluster characteristics"""
        cluster_analysis = rfm_data.groupby('Cluster').agg({
            'Recency': ['mean', 'median'],
            'Frequency': ['mean', 'median'],
            'Monetary': ['mean', 'median', 'sum'],
            'CustomerID': 'count'
        }).round(2)
        
        cluster_analysis.columns = ['_'.join(col).strip() for col in cluster_analysis.columns]
        cluster_analysis = cluster_analysis.reset_index()
        
        return cluster_analysis
    
    def _log_cluster_distribution(self, rfm_data: pd.DataFrame) -> None:
        """Log cluster distribution"""
        cluster_counts = rfm_data['Cluster'].value_counts().sort_index()
        logger.info("Cluster distribution:")
        for cluster, count in cluster_counts.items():
            percentage = (count / len(rfm_data)) * 100
            logger.info(f"  Cluster {cluster}: {count} customers ({percentage:.1f}%)")
    
    def get_cluster_centers(self) -> np.ndarray:
        """Get cluster centers in original scale"""
        if self.kmeans is None:
            raise ValueError("Clustering not performed yet")
        
        # Transform centers back to original scale
        centers_scaled = self.kmeans.cluster_centers_
        centers_original = self.scaler.inverse_transform(centers_scaled)
        
        return centers_original
    
    @staticmethod
    def generate_cluster_summary(rfm_data: pd.DataFrame) -> str:
        """Generate cluster summary for AI labeling"""
        cluster_summary = ""
        
        for cluster in sorted(rfm_data['Cluster'].unique()):
            cluster_data = rfm_data[rfm_data['Cluster'] == cluster]
            avg_recency = cluster_data['Recency'].mean()
            avg_frequency = cluster_data['Frequency'].mean()
            avg_monetary = cluster_data['Monetary'].mean()
            count = len(cluster_data)
            
            cluster_summary += f"""Cluster {cluster}:
- Size: {count} customers
- Avg Recency: {avg_recency:.1f} days
- Avg Frequency: {avg_frequency:.1f} transactions
- Avg Monetary: ${avg_monetary:.2f}

"""
        
        return cluster_summary
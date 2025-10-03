"""
Refactored RFM Analytics Pipeline
Main orchestrator using modular components with best practices
"""

import pandas as pd
import os
import logging
from typing import Dict, Any, Optional

from data_processor import DataProcessor
from rfm_analyzer import RFMAnalyzer
from clustering_engine import ClusteringEngine
from ai_service import AIService
from report_generator import ReportGenerator

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class RFMPipeline:
    """
    Refactored RFM Analytics Pipeline with proper separation of concerns
    """
    
    def __init__(self, data_path: str = None, api_key: str = None, output_path: str = None):
        """Initialize the RFM Pipeline with configuration"""
        # Import configuration
        try:
            import sys
            sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'config'))
            from config import GEMINI_API_KEY, DATA_PATH, OUTPUT_PATH
            
            self.data_path = data_path or DATA_PATH
            self.api_key = api_key or GEMINI_API_KEY
            self.output_path = output_path or OUTPUT_PATH
        except ImportError:
            self.data_path = data_path
            self.api_key = api_key
            self.output_path = output_path or "output/"
        
        # Initialize components
        self.data_processor = DataProcessor()
        self.rfm_analyzer = RFMAnalyzer()
        self.clustering_engine = ClusteringEngine()
        self.ai_service = AIService(self.api_key) if self.api_key else None
        self.report_generator = ReportGenerator()
        
        # Data storage
        self.raw_data: Optional[pd.DataFrame] = None
        self.rfm_data: Optional[pd.DataFrame] = None
        self.cluster_analysis: Optional[pd.DataFrame] = None
        self.ai_recommendations: Optional[str] = None
        
        logger.info("RFM Pipeline initialized successfully")
    
    def load_and_prepare_data(self) -> pd.DataFrame:
        """Load and prepare the e-commerce data"""
        logger.info("Step 1: Loading and preparing data...")
        
        self.raw_data = self.data_processor.load_and_clean_data(self.data_path)
        self.data_processor.validate_data(self.raw_data)
        
        logger.info(f"✓ Data loaded: {len(self.raw_data)} transactions, {self.raw_data['CustomerID'].nunique()} unique customers")
        return self.raw_data
    
    def calculate_rfm_metrics(self) -> pd.DataFrame:
        """Calculate RFM metrics and segment customers"""
        logger.info("Step 2: Calculating RFM metrics...")
        
        if self.raw_data is None:
            raise ValueError("Data not loaded. Call load_and_prepare_data() first.")
        
        # Calculate RFM metrics
        self.rfm_data = self.rfm_analyzer.calculate_rfm_metrics(self.raw_data)
        
        # Segment customers
        self.rfm_data = self.rfm_analyzer.segment_customers(self.rfm_data)
        
        logger.info(f"✓ RFM analysis completed for {len(self.rfm_data)} customers")
        return self.rfm_data
    
    def perform_clustering(self) -> tuple[pd.DataFrame, pd.DataFrame]:
        """Perform K-means clustering with AI labeling"""
        logger.info("Step 3: Performing clustering analysis...")
        
        if self.rfm_data is None:
            raise ValueError("RFM data not available. Call calculate_rfm_metrics() first.")
        
        # Perform clustering
        self.rfm_data, self.cluster_analysis = self.clustering_engine.perform_clustering(self.rfm_data)
        
        # Generate AI cluster labels if AI service is available
        if self.ai_service:
            cluster_summary = self.clustering_engine.generate_cluster_summary(self.rfm_data)
            cluster_labels = self.ai_service.generate_cluster_labels(cluster_summary)
            
            # Apply cluster labels
            self.rfm_data['Cluster_Label'] = self.rfm_data['Cluster'].map(cluster_labels)
            self.cluster_analysis['Cluster_Label'] = self.cluster_analysis['Cluster'].map(cluster_labels)
            
            logger.info("✓ AI cluster labels applied successfully")
        else:
            # Fallback labels
            self.rfm_data['Cluster_Label'] = 'Cluster ' + self.rfm_data['Cluster'].astype(str)
            self.cluster_analysis['Cluster_Label'] = 'Cluster ' + self.cluster_analysis['Cluster'].astype(str)
            logger.warning("AI service not available, using default cluster labels")
        
        logger.info("✓ Clustering analysis completed")
        return self.rfm_data, self.cluster_analysis
    
    def generate_ai_recommendations(self) -> Optional[str]:
        """Generate comprehensive business recommendations using AI"""
        logger.info("Step 4: Generating AI-powered business recommendations...")
        
        if self.rfm_data is None or self.cluster_analysis is None:
            raise ValueError("Analysis not complete. Run clustering first.")
        
        if not self.ai_service:
            logger.warning("AI service not available, skipping recommendations")
            return None
        
        # Generate data summary
        data_summary = self.report_generator.generate_data_summary(self.rfm_data, self.cluster_analysis)
        
        # Generate AI recommendations
        output_file = os.path.join(self.output_path, "ai_recommendations.md")
        self.ai_recommendations = self.ai_service.generate_business_recommendations(data_summary, output_file)
        
        if self.ai_recommendations:
            logger.info("✓ AI recommendations generated successfully")
        else:
            logger.error("✗ Failed to generate AI recommendations")
        
        return self.ai_recommendations
    
    def save_results(self) -> None:
        """Save analysis results to files"""
        logger.info("Step 5: Saving results...")
        
        if self.rfm_data is None:
            raise ValueError("No results to save. Run the complete pipeline first.")
        
        # Ensure output directory exists
        os.makedirs(self.output_path, exist_ok=True)
        
        # Save RFM results
        output_file = os.path.join(self.output_path, "rfm_clustering_results.csv")
        self.rfm_data.to_csv(output_file, index=False)
        
        logger.info(f"✓ Results saved to: {output_file}")
    
    def run_complete_pipeline(self) -> Dict[str, Any]:
        """Run the complete RFM analysis pipeline"""
        logger.info("=" * 80)
        logger.info("STARTING COMPLETE RFM CLUSTERING PIPELINE")
        logger.info("=" * 80)
        
        try:
            # Execute pipeline steps
            self.load_and_prepare_data()
            self.calculate_rfm_metrics()
            self.perform_clustering()
            self.generate_ai_recommendations()
            self.save_results()
            
            # Generate executive summary
            executive_summary = self.report_generator.generate_executive_summary(
                self.rfm_data, self.cluster_analysis
            )
            
            logger.info("=" * 80)
            logger.info("PIPELINE COMPLETED SUCCESSFULLY")
            logger.info("=" * 80)
            
            return {
                'rfm_data': self.rfm_data,
                'cluster_analysis': self.cluster_analysis,
                'ai_recommendations': self.ai_recommendations,
                'executive_summary': executive_summary
            }
            
        except Exception as e:
            logger.error(f"Pipeline failed: {str(e)}")
            raise
    
    def get_pipeline_status(self) -> Dict[str, bool]:
        """Get current pipeline execution status"""
        return {
            'data_loaded': self.raw_data is not None,
            'rfm_calculated': self.rfm_data is not None,
            'clustering_done': self.cluster_analysis is not None,
            'ai_recommendations_generated': self.ai_recommendations is not None,
            'ai_service_available': self.ai_service is not None
        }
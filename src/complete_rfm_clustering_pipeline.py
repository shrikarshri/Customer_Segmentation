import pandas as pd
import numpy as np
import os
import sys
from datetime import datetime
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import google.generativeai as genai
import warnings
warnings.filterwarnings('ignore')

# Import configuration
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'config'))
try:
    from config import GEMINI_API_KEY, DATA_PATH, OUTPUT_PATH
except ImportError:
    GEMINI_API_KEY = None
    DATA_PATH = None
    OUTPUT_PATH = "../output/"

class RFMClusteringPipeline:
    def __init__(self, data_path=None, api_key=None):
        """Initialize the RFM Clustering Pipeline"""
        self.data_path = data_path or DATA_PATH
        self.api_key = api_key or GEMINI_API_KEY
        self.df = None
        self.rfm_data = None
        self.clustered_data = None
        self.cluster_analysis = None
        
        # Configure Gemini AI
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(
            model_name='gemini-2.0-flash-exp',
            system_instruction="""You are a senior data scientist and business strategist with 10+ years of experience in customer analytics and e-commerce. 
            Your expertise includes customer segmentation, RFM analysis, business strategy, campaign development, customer retention, and data-driven marketing recommendations. 
            Provide detailed, actionable insights with specific business recommendations, campaign ideas, and retention strategies."""
        )
    
    def load_and_prepare_data(self):
        """Load and prepare the e-commerce data"""
        print("[*] Loading and preparing data...")
        
        # Load data
        self.df = pd.read_csv(self.data_path)
        
        # Data cleaning and preparation
        self.df['Date of purchase'] = pd.to_datetime(self.df['Date of purchase'], format='%d-%m-%Y')
        self.df = self.df[self.df['Cancelled_status'] != True]  # Remove cancelled orders
        self.df = self.df[self.df['Price'] > 0]  # Remove negative prices
        
        print(f"[✓] Data loaded: {len(self.df)} transactions, {self.df['CustomerID'].nunique()} unique customers")
        return self.df
    
    def calculate_rfm_metrics(self):
        """Calculate RFM (Recency, Frequency, Monetary) metrics"""
        print("[*] Calculating RFM metrics...")
        
        # Set analysis date as the latest date in dataset + 1 day
        analysis_date = self.df['Date of purchase'].max() + pd.Timedelta(days=1)
        
        # Calculate RFM metrics
        rfm = self.df.groupby('CustomerID').agg({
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
        
        # Create customer segments based on RFM scores
        def segment_customers(row):
            if row['RFM_Score_Numeric'] >= 13:
                return 'Champions'
            elif row['RFM_Score_Numeric'] >= 11:
                return 'Loyal Customers'
            elif row['RFM_Score_Numeric'] >= 8:
                return 'Potential Loyalists'
            elif row['RFM_Score_Numeric'] >= 6:
                return 'At Risk'
            else:
                return 'Lost Customers'
        
        rfm['Segment'] = rfm.apply(segment_customers, axis=1)
        
        self.rfm_data = rfm
        print(f"[✓] RFM analysis completed for {len(rfm)} customers")
        
        # Print segment distribution
        segment_counts = rfm['Segment'].value_counts()
        print("\n[*] Customer Segment Distribution:")
        for segment, count in segment_counts.items():
            percentage = (count / len(rfm)) * 100
            print(f"   {segment}: {count} customers ({percentage:.1f}%)")
        
        return rfm
    
    def perform_clustering(self, n_clusters=5):
        """Perform K-means clustering on RFM data"""
        print(f"\n[*] Performing K-means clustering with {n_clusters} clusters...")
        
        # Prepare data for clustering
        clustering_data = self.rfm_data[['Recency', 'Frequency', 'Monetary']].copy()
        
        # Standardize the data
        scaler = StandardScaler()
        clustering_data_scaled = scaler.fit_transform(clustering_data)
        
        # Perform K-means clustering
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        self.rfm_data['Cluster'] = kmeans.fit_predict(clustering_data_scaled)
        
        # Analyze clusters
        cluster_analysis = self.rfm_data.groupby('Cluster').agg({
            'Recency': ['mean', 'median'],
            'Frequency': ['mean', 'median'],
            'Monetary': ['mean', 'median', 'sum'],
            'CustomerID': 'count'
        }).round(2)
        
        cluster_analysis.columns = ['_'.join(col).strip() for col in cluster_analysis.columns]
        cluster_analysis = cluster_analysis.reset_index()
        
        # Generate AI-powered cluster labels
        print("[*] Generating AI-powered cluster labels...")
        cluster_labels = self.generate_cluster_labels()
        
        # Apply cluster labels
        if cluster_labels:
            self.rfm_data['Cluster_Label'] = self.rfm_data['Cluster'].map(cluster_labels)
            cluster_analysis['Cluster_Label'] = cluster_analysis['Cluster'].map(cluster_labels)
        else:
            self.rfm_data['Cluster_Label'] = 'Cluster ' + self.rfm_data['Cluster'].astype(str)
            cluster_analysis['Cluster_Label'] = 'Cluster ' + cluster_analysis['Cluster'].astype(str)
        
        self.clustered_data = self.rfm_data
        self.cluster_analysis = cluster_analysis
        
        print(f"[✓] Clustering completed with AI labels:")
        for cluster, label in cluster_labels.items():
            count = len(self.rfm_data[self.rfm_data['Cluster'] == cluster])
            percentage = (count / len(self.rfm_data)) * 100
            print(f"   {label}: {count} customers ({percentage:.1f}%)")
        
        return self.rfm_data, cluster_analysis
    
    def generate_cluster_labels(self):
        """Generate meaningful cluster labels using AI"""
        try:
            # Create cluster summary for AI
            cluster_summary = ""
            for cluster in sorted(self.rfm_data['Cluster'].unique()):
                cluster_data = self.rfm_data[self.rfm_data['Cluster'] == cluster]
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
            
            prompt = f"""Based on these customer clusters from RFM analysis, provide meaningful business names for each cluster:

{cluster_summary}

Provide ONLY the cluster labels in this exact format:
0: [Label Name]
1: [Label Name]
2: [Label Name]
3: [Label Name]
4: [Label Name]

Use descriptive business terms like "High-Value Loyalists", "Bargain Hunters", "VIP Customers", "Occasional Buyers", etc."""
            
            response = self.model.generate_content(prompt)
            
            # Parse the response
            cluster_labels = {}
            for line in response.text.strip().split('\n'):
                if ':' in line:
                    parts = line.split(':', 1)
                    if len(parts) == 2:
                        cluster_id = int(parts[0].strip())
                        label = parts[1].strip()
                        cluster_labels[cluster_id] = label
            
            return cluster_labels
            
        except Exception as e:
            print(f"[WARNING] Could not generate AI cluster labels: {str(e)}")
            # Fallback to default labels
            return {i: f"Cluster {i}" for i in sorted(self.rfm_data['Cluster'].unique())}
    
    def generate_data_summary(self):
        """Generate comprehensive data summary for Gemini AI"""
        
        # Basic statistics
        total_customers = len(self.rfm_data)
        total_revenue = self.rfm_data['Monetary'].sum()
        avg_recency = self.rfm_data['Recency'].mean()
        avg_frequency = self.rfm_data['Frequency'].mean()
        avg_monetary = self.rfm_data['Monetary'].mean()
        
        # RFM segment analysis
        segment_analysis = self.rfm_data.groupby('Segment').agg({
            'CustomerID': 'count',
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': ['mean', 'sum']
        }).round(2)
        
        # Cluster analysis summary
        cluster_summary = self.cluster_analysis.copy()
        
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
        for segment in self.rfm_data['Segment'].unique():
            segment_data = self.rfm_data[self.rfm_data['Segment'] == segment]
            count = len(segment_data)
            percentage = (count / total_customers) * 100
            avg_recency = segment_data['Recency'].mean()
            avg_frequency = segment_data['Frequency'].mean()
            avg_monetary = segment_data['Monetary'].mean()
            total_value = segment_data['Monetary'].sum()
            
            summary += f"""
{segment.upper()}:
- Count: {count:,} customers ({percentage:.1f}%)
- Avg Recency: {avg_recency:.1f} days
- Avg Frequency: {avg_frequency:.1f} transactions
- Avg Monetary: ${avg_monetary:,.2f}
- Total Value: ${total_value:,.2f}
- Revenue Share: {(total_value/total_revenue)*100:.1f}%
"""
        
        summary += f"""

K-MEANS CLUSTERING RESULTS ({len(cluster_summary)} clusters):
"""
        
        # Add cluster details
        for _, cluster in cluster_summary.iterrows():
            cluster_id = int(cluster['Cluster'])
            cluster_label = cluster.get('Cluster_Label', f'Cluster {cluster_id}')
            count = int(cluster['CustomerID_count'])
            percentage = (count / total_customers) * 100
            
            summary += f"""
{cluster_label.upper()} (Cluster {cluster_id}):
- Size: {count:,} customers ({percentage:.1f}%)
- Avg Recency: {cluster['Recency_mean']:.1f} days
- Avg Frequency: {cluster['Frequency_mean']:.1f} transactions
- Avg Monetary: ${cluster['Monetary_mean']:,.2f}
- Total Revenue: ${cluster['Monetary_sum']:,.2f}
- Revenue Share: {(cluster['Monetary_sum']/total_revenue)*100:.1f}%
"""
        
        # Add top insights
        best_segment = self.rfm_data.groupby('Segment')['Monetary'].sum().idxmax()
        worst_segment = self.rfm_data.groupby('Segment')['Monetary'].sum().idxmin()
        
        summary += f"""

KEY INSIGHTS:
- Highest Value Segment: {best_segment}
- Lowest Value Segment: {worst_segment}
- Customer Lifetime Value varies significantly across segments
- Clear segmentation patterns identified for targeted marketing
"""
        
        return summary
    
    def get_ai_recommendations(self):
        """Get comprehensive business recommendations from Gemini AI"""
        print("\n[*] Generating AI-powered business recommendations...")
        
        data_summary = self.generate_data_summary()
        
        prompt = f"""
Based on the following customer segmentation and clustering analysis, provide comprehensive business recommendations:

{data_summary}

Do not include any introductory text or preamble. Start directly with the analysis.

Provide detailed analysis and recommendations covering:

1. CUSTOMER SEGMENT INSIGHTS:
   - Detailed characterization of each RFM segment
   - Business value and strategic importance of each segment
   - Customer behavior patterns and trends

2. CLUSTER ANALYSIS & LABELING:
   - Meaningful business names for each cluster
   - Detailed cluster characteristics and behaviors
   - Strategic value assessment for each cluster

3. TARGETED MARKETING STRATEGIES:
   - Specific campaign recommendations for each segment/cluster
   - Personalization strategies and messaging approaches
   - Channel recommendations (email, social, direct mail, etc.)
   - Budget allocation suggestions

4. CUSTOMER RETENTION PROGRAMS:
   - Retention strategies for high-value segments
   - Win-back campaigns for at-risk customers
   - Loyalty program recommendations
   - Churn prevention tactics

5. REVENUE OPTIMIZATION:
   - Cross-selling and upselling opportunities
   - Pricing strategies for different segments
   - Product recommendations by segment
   - Customer lifetime value improvement tactics

6. IMPLEMENTATION ROADMAP:
   - Priority actions for next 3, 6, and 12 months
   - Resource allocation recommendations
   - Key performance indicators (KPIs) to track
   - Success metrics and monitoring strategies

7. BUSINESS IMPACT PROJECTIONS:
   - Expected revenue impact of recommendations
   - Customer retention improvement estimates
   - ROI projections for marketing investments

Provide specific, actionable recommendations that can be immediately implemented by the business team.
"""
        
        try:
            response = self.model.generate_content(prompt)
            # Save to markdown file for Streamlit
            os.makedirs(OUTPUT_PATH, exist_ok=True)
            with open(os.path.join(OUTPUT_PATH, "ai_recommendations.md"), "w", encoding="utf-8") as f:
                f.write(response.text)
            
            return response.text
        except Exception as e:
            print(f"[ERROR] Failed to generate AI recommendations: {str(e)}")
            return None
    
    def save_results(self, output_path="../output/rfm_clustering_results.csv"):
        """Save the complete analysis results"""
        if self.clustered_data is not None:
            import os
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            self.clustered_data.to_csv(output_path, index=False)
            print(f"[✓] Results saved to {output_path}")
        else:
            print("[ERROR] No results to save. Run the complete pipeline first.")
    
    def run_complete_pipeline(self):
        """Run the complete RFM analysis and clustering pipeline"""
        print("="*80)
        print("STARTING COMPLETE RFM CLUSTERING PIPELINE")
        print("="*80)
        
        # Step 1: Load and prepare data
        self.load_and_prepare_data()
        
        # Step 2: Calculate RFM metrics
        self.calculate_rfm_metrics()
        
        # Step 3: Perform clustering
        self.perform_clustering()
        
        # Step 4: Get AI recommendations
        print("\n" + "="*80)
        print("AI-POWERED BUSINESS RECOMMENDATIONS")
        print("="*80)
        
        recommendations = self.get_ai_recommendations()
        
        if recommendations:
            print(recommendations)
        else:
            print("[ERROR] Could not generate AI recommendations")
        
        # Step 5: Save results
        self.save_results()
        
        print("\n" + "="*80)
        print("PIPELINE COMPLETED SUCCESSFULLY")
        print("="*80)
        
        return {
            'rfm_data': self.rfm_data,
            'cluster_analysis': self.cluster_analysis,
            'ai_recommendations': recommendations
        }

def main():
    """Main function to run the complete pipeline"""
    
    # Configuration
    DATA_PATH = r"c:\Users\vaishnavi\Documents\Project_Shrikar\E-Commerce Domain\E-com_Data.csv"
    API_KEY = "AIzaSyBrHJsoVNdg5oZk48db9hbop7QdBOfbrUc"
    
    # Initialize and run pipeline
    pipeline = RFMClusteringPipeline(DATA_PATH, API_KEY)
    results = pipeline.run_complete_pipeline()
    
    # Additional analysis summary
    print("\n" + "="*80)
    print("ANALYSIS SUMMARY")
    print("="*80)
    
    if results['rfm_data'] is not None:
        print(f"✓ RFM Analysis: {len(results['rfm_data'])} customers analyzed")
        print(f"✓ Segmentation: {results['rfm_data']['Segment'].nunique()} RFM segments created")
        print(f"✓ Clustering: {results['rfm_data']['Cluster'].nunique()} AI-labeled clusters identified")
        print(f"✓ AI Recommendations: {'Generated' if results['ai_recommendations'] else 'Failed'}")
        
        # Show top customers by value
        top_customers = results['rfm_data'].nlargest(5, 'Monetary')[['CustomerID', 'Segment', 'Cluster_Label', 'Monetary', 'Frequency', 'Recency']]
        print(f"\nTop 5 Customers by Value:")
        print(top_customers.to_string(index=False))
        
        # Show segment summary
        segment_summary = results['rfm_data'].groupby('Segment').agg({
            'CustomerID': 'count',
            'Monetary': 'sum'
        }).sort_values('Monetary', ascending=False)
        
        print(f"\nSegment Revenue Summary:")
        for segment, data in segment_summary.iterrows():
            print(f"  {segment}: {data['CustomerID']} customers, ${data['Monetary']:,.2f} revenue")
        
        # Show cluster summary with AI labels
        cluster_summary = results['rfm_data'].groupby('Cluster_Label').agg({
            'CustomerID': 'count',
            'Monetary': 'sum'
        }).sort_values('Monetary', ascending=False)
        
        print(f"\nCluster Revenue Summary (AI-Labeled):")
        for cluster_label, data in cluster_summary.iterrows():
            print(f"  {cluster_label}: {data['CustomerID']} customers, ${data['Monetary']:,.2f} revenue")

if __name__ == "__main__":
    main()
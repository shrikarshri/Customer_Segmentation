import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import google.generativeai as genai
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from rfm_pipeline import RFMPipeline

# Page config
st.set_page_config(
    page_title="RFM Customer Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #1f77b4;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def get_pipeline():
    """Get the RFM pipeline instance"""
    return RFMPipeline()  # Uses config file defaults

@st.cache_data
def load_and_analyze_data():
    """Load data and run RFM analysis"""
    try:
        pipeline = get_pipeline()
        
        # Run complete pipeline
        pipeline.load_and_prepare_data()
        pipeline.calculate_rfm_metrics()
        pipeline.perform_clustering()
        
        return pipeline.rfm_data.copy(), pipeline.cluster_analysis.copy()
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None, None

def get_comprehensive_ai_insights():
    """Get comprehensive AI insights from markdown file"""
    try:
        # First try to read from existing file
        ai_file_path = "output/ai_recommendations.md"
        if os.path.exists(ai_file_path):
            with open(ai_file_path, "r", encoding="utf-8") as f:
                return f.read()
        
        # If file doesn't exist, generate new recommendations
        pipeline = get_pipeline()
        return pipeline.get_ai_recommendations()
    except Exception as e:
        return f"AI insights temporarily unavailable: {str(e)}"

def create_charts(rfm_data):
    """Create interactive charts with improved cluster visualization"""
    
    # 1. Segment Distribution
    segment_counts = rfm_data['Segment'].value_counts()
    fig1 = px.pie(
        values=segment_counts.values,
        names=segment_counts.index,
        title="Customer Segment Distribution",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig1.update_traces(textposition='inside', textinfo='percent+label')
    
    # 2. Revenue by Segment
    segment_revenue = rfm_data.groupby('Segment')['Monetary'].sum().sort_values(ascending=False)
    fig2 = px.bar(
        x=segment_revenue.index,
        y=segment_revenue.values,
        title="Revenue by Customer Segment",
        labels={'x': 'Segment', 'y': 'Revenue ($)'},
        color=segment_revenue.values,
        color_continuous_scale='viridis'
    )
    fig2.update_layout(xaxis_tickangle=-45)
    
    # 3. RFM Scatter Plot
    fig3 = px.scatter_3d(
        rfm_data,
        x='Recency',
        y='Frequency', 
        z='Monetary',
        color='Segment',
        title="3D RFM Analysis",
        labels={'Recency': 'Days Since Last Purchase', 'Frequency': 'Purchase Frequency', 'Monetary': 'Total Spent ($)'},
        hover_data=['CustomerID']
    )
    
    # 4. Improved Cluster Visualization - Multiple views with AI labels
    fig4 = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Frequency vs Monetary', 'Recency vs Monetary', 'Recency vs Frequency', 'Cluster Centers'),
        specs=[[{"type": "scatter"}, {"type": "scatter"}],
               [{"type": "scatter"}, {"type": "scatter"}]]
    )
    
    # Color palette for clusters
    colors = px.colors.qualitative.Set1
    
    # Use AI labels if available, otherwise fall back to cluster numbers
    cluster_col = 'Cluster_Label' if 'Cluster_Label' in rfm_data.columns else 'Cluster'
    
    for i, cluster_label in enumerate(sorted(rfm_data[cluster_col].unique())):
        cluster_data = rfm_data[rfm_data[cluster_col] == cluster_label]
        color = colors[i % len(colors)]
        
        # Frequency vs Monetary
        fig4.add_trace(
            go.Scatter(x=cluster_data['Frequency'], y=cluster_data['Monetary'],
                      mode='markers', name=cluster_label,
                      marker=dict(color=color, size=8, opacity=0.7),
                      showlegend=True),
            row=1, col=1
        )
        
        # Recency vs Monetary
        fig4.add_trace(
            go.Scatter(x=cluster_data['Recency'], y=cluster_data['Monetary'],
                      mode='markers', name=cluster_label,
                      marker=dict(color=color, size=8, opacity=0.7),
                      showlegend=False),
            row=1, col=2
        )
        
        # Recency vs Frequency
        fig4.add_trace(
            go.Scatter(x=cluster_data['Recency'], y=cluster_data['Frequency'],
                      mode='markers', name=cluster_label,
                      marker=dict(color=color, size=8, opacity=0.7),
                      showlegend=False),
            row=2, col=1
        )
    
    # Cluster centers with AI labels
    if 'Cluster_Label' in rfm_data.columns:
        cluster_centers = rfm_data.groupby(['Cluster', 'Cluster_Label'])[['Recency', 'Frequency', 'Monetary']].mean().reset_index()
        for i, row in cluster_centers.iterrows():
            color = colors[i % len(colors)]
            fig4.add_trace(
                go.Scatter(x=[row['Frequency']], y=[row['Monetary']],
                          mode='markers+text', name=f"Center: {row['Cluster_Label']}",
                          marker=dict(color=color, size=20, symbol='star'),
                          text=[f'★'], textposition='middle center',
                          showlegend=False),
                row=2, col=2
            )
    else:
        cluster_centers = rfm_data.groupby('Cluster')[['Recency', 'Frequency', 'Monetary']].mean()
        for i, (cluster, center) in enumerate(cluster_centers.iterrows()):
            color = colors[i % len(colors)]
            fig4.add_trace(
                go.Scatter(x=[center['Frequency']], y=[center['Monetary']],
                          mode='markers+text', name=f'Center {cluster}',
                          marker=dict(color=color, size=20, symbol='star'),
                          text=[f'C{cluster}'], textposition='middle center',
                          showlegend=False),
                row=2, col=2
            )
    
    fig4.update_xaxes(title_text="Frequency", row=1, col=1)
    fig4.update_yaxes(title_text="Monetary", row=1, col=1)
    fig4.update_xaxes(title_text="Recency", row=1, col=2)
    fig4.update_yaxes(title_text="Monetary", row=1, col=2)
    fig4.update_xaxes(title_text="Recency", row=2, col=1)
    fig4.update_yaxes(title_text="Frequency", row=2, col=1)
    fig4.update_xaxes(title_text="Frequency", row=2, col=2)
    fig4.update_yaxes(title_text="Monetary", row=2, col=2)
    
    fig4.update_layout(height=800, title_text="Comprehensive Cluster Analysis")
    
    return fig1, fig2, fig3, fig4

def main():
    """Main Streamlit app"""
    
    # Header
    st.title("🎯 RFM Customer Analytics Dashboard")
    st.markdown("**AI-Powered Customer Segmentation & Business Intelligence**")
    
    # Sidebar
    st.sidebar.header("📊 Dashboard Controls")
    
    # Load data
    with st.spinner("Loading and analyzing customer data..."):
        rfm_data, cluster_analysis = load_and_analyze_data()
        pipeline = get_pipeline()
    
    if rfm_data is None:
        st.error("Failed to load data. Please check the data file path.")
        return
    
    # Main metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Customers", f"{len(rfm_data):,}")
    with col2:
        st.metric("Total Revenue", f"${rfm_data['Monetary'].sum():,.0f}")
    with col3:
        st.metric("Avg Order Value", f"${rfm_data['Monetary'].mean():,.0f}")
    with col4:
        st.metric("Customer Segments", rfm_data['Segment'].nunique())
    
    # Tabs for different views
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "🎯 Segments", "🔍 Clusters", "🤖 AI Insights", "📈 Advanced Analytics"])
    
    with tab1:
        st.header("Customer Analytics Overview")
        
        # Create charts
        fig1, fig2, fig3, fig4 = create_charts(rfm_data)
        
        col1, col2 = st.columns(2)
        with col1:
            st.plotly_chart(fig1, config={'displayModeBar': True}, use_container_width=True)
        with col2:
            st.plotly_chart(fig2, config={'displayModeBar': True}, use_container_width=True)
        
        st.plotly_chart(fig3, config={'displayModeBar': True}, use_container_width=True)
    
    with tab2:
        st.header("Customer Segmentation Analysis")
        
        # Segment selector
        selected_segment = st.selectbox("Select Segment", rfm_data['Segment'].unique())
        
        # Segment details
        segment_data = rfm_data[rfm_data['Segment'] == selected_segment]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Customers", len(segment_data))
        with col2:
            st.metric("Avg Revenue", f"${segment_data['Monetary'].mean():,.0f}")
        with col3:
            st.metric("Total Revenue", f"${segment_data['Monetary'].sum():,.0f}")
        
        # Segment data table
        st.subheader(f"{selected_segment} Customer Details")
        st.dataframe(segment_data.head(10))
        
        # Segment comparison
        st.subheader("Segment Comparison")
        segment_summary = rfm_data.groupby('Segment').agg({
            'CustomerID': 'count',
            'Recency': 'mean',
            'Frequency': 'mean',
            'Monetary': ['mean', 'sum']
        }).round(2)
        st.dataframe(segment_summary)
    
    with tab3:
        st.header("Cluster Analysis")
        
        # Cluster visualization
        st.plotly_chart(fig4, config={'displayModeBar': True}, use_container_width=True)
        
        # Cluster details
        st.subheader("Cluster Statistics")
        if cluster_analysis is not None:
            st.dataframe(cluster_analysis)
        
        # Cluster selector with AI labels
        cluster_col = 'Cluster_Label' if 'Cluster_Label' in rfm_data.columns else 'Cluster'
        selected_cluster = st.selectbox("Select Cluster", sorted(rfm_data[cluster_col].unique()))
        cluster_data = rfm_data[rfm_data[cluster_col] == selected_cluster]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Cluster Size", len(cluster_data))
        with col2:
            st.metric("Avg Recency", f"{cluster_data['Recency'].mean():.0f} days")
        with col3:
            st.metric("Avg Frequency", f"{cluster_data['Frequency'].mean():.1f}")
    
    with tab4:
        st.header("🤖 AI-Powered Business Insights")
        st.markdown("*Comprehensive business recommendations powered by Gemini AI*")
        
        # Generate comprehensive AI insights button
        if st.button("🚀 Generate Complete AI Analysis", type="primary", help="Get the same comprehensive insights as main.py"):
            with st.spinner("Generating comprehensive AI business recommendations..."):
                insights = get_comprehensive_ai_insights()
                
                if insights and "temporarily unavailable" not in insights:
                    st.success("✅ AI Analysis Complete!")
                    st.markdown(insights)
                else:
                    st.error("Failed to generate AI insights. Please try again.")
        
        # Show existing recommendations if available
        ai_file_path = "output/ai_recommendations.md"
        if os.path.exists(ai_file_path):
            st.subheader("📋 Latest AI Recommendations")
            if st.button("📖 View Complete Analysis"):
                with open(ai_file_path, "r", encoding="utf-8") as f:
                    st.markdown(f.read())
        
        st.divider()
        
        # Quick insights section
        st.subheader("📊 Quick Business Insights")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Segment insights
            champions = len(rfm_data[rfm_data['Segment'] == 'Champions'])
            loyal = len(rfm_data[rfm_data['Segment'] == 'Loyal Customers'])
            at_risk = len(rfm_data[rfm_data['Segment'] == 'At Risk'])
            lost = len(rfm_data[rfm_data['Segment'] == 'Lost Customers'])
            
            st.info(f"🏆 **Champions ({champions} customers)**\nImplement VIP program with exclusive benefits")
            st.success(f"💎 **Loyal Customers ({loyal} customers)**\nMaintain engagement with loyalty rewards")
            st.warning(f"⚠️ **At Risk ({at_risk} customers)**\nLaunch win-back campaign with 30% discount")
            st.error(f"😞 **Lost Customers ({lost} customers)**\nRe-engagement campaign with special offers")
        
        with col2:
            # Revenue insights
            total_revenue = rfm_data['Monetary'].sum()
            avg_order_value = rfm_data['Monetary'].mean()
            top_20_percent = rfm_data.nlargest(int(len(rfm_data) * 0.2), 'Monetary')['Monetary'].sum()
            
            st.metric("Total Revenue", f"${total_revenue:,.0f}")
            st.metric("Average Customer Value", f"${avg_order_value:,.0f}")
            st.metric("Top 20% Revenue Share", f"{(top_20_percent/total_revenue)*100:.1f}%")
            
            # Cluster insights with AI labels
            cluster_col = 'Cluster_Label' if 'Cluster_Label' in rfm_data.columns else 'Cluster'
            best_cluster = rfm_data.groupby(cluster_col)['Monetary'].mean().idxmax()
            st.info(f"🎯 **Best Performing Cluster: {best_cluster}**\nFocus marketing efforts here")
    
    with tab5:
        st.header("📈 Advanced Analytics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎯 Customer Lifetime Value Analysis")
            
            # CLV calculation
            rfm_data['CLV_Estimate'] = rfm_data['Monetary'] * (rfm_data['Frequency'] / rfm_data['Recency']) * 365
            
            clv_by_segment = rfm_data.groupby('Segment')['CLV_Estimate'].mean().sort_values(ascending=False)
            
            fig_clv = px.bar(
                x=clv_by_segment.index,
                y=clv_by_segment.values,
                title="Estimated Customer Lifetime Value by Segment",
                labels={'x': 'Segment', 'y': 'CLV ($)'},
                color=clv_by_segment.values,
                color_continuous_scale='viridis'
            )
            st.plotly_chart(fig_clv, config={'displayModeBar': True}, use_container_width=True)
            
            # Top customers table with AI cluster labels
            st.subheader("🏆 Top 10 Customers by Value")
            cluster_col = 'Cluster_Label' if 'Cluster_Label' in rfm_data.columns else 'Cluster'
            top_customers = rfm_data.nlargest(10, 'Monetary')[['CustomerID', 'Segment', cluster_col, 'Monetary', 'Frequency', 'Recency']]
            st.dataframe(top_customers, use_container_width=True)
        
        with col2:
            st.subheader("📊 RFM Score Distribution")
            
            # RFM score histogram
            fig_rfm_dist = px.histogram(
                rfm_data,
                x='RFM_Score_Numeric',
                nbins=15,
                title="RFM Score Distribution",
                labels={'x': 'RFM Score', 'y': 'Number of Customers'}
            )
            st.plotly_chart(fig_rfm_dist, config={'displayModeBar': True}, use_container_width=True)
            
            # Correlation matrix
            st.subheader("🔗 RFM Correlation Matrix")
            corr_matrix = rfm_data[['Recency', 'Frequency', 'Monetary']].corr()
            
            fig_corr = px.imshow(
                corr_matrix,
                text_auto=True,
                aspect="auto",
                title="RFM Metrics Correlation",
                color_continuous_scale='RdBu'
            )
            st.plotly_chart(fig_corr, config={'displayModeBar': True}, use_container_width=True)
    
    # Sidebar data download
    st.sidebar.header("📥 Download Data")
    
    csv = rfm_data.to_csv(index=False)
    st.sidebar.download_button(
        label="Download RFM Results",
        data=csv,
        file_name="rfm_analysis_results.csv",
        mime="text/csv"
    )
    
    # Enhanced data preview in sidebar
    st.sidebar.header("📋 Data Preview")
    st.sidebar.dataframe(rfm_data.head())
    
    # Summary statistics in sidebar
    st.sidebar.header("📊 Quick Stats")
    st.sidebar.metric("Total Customers", f"{len(rfm_data):,}")
    st.sidebar.metric("Avg Recency", f"{rfm_data['Recency'].mean():.0f} days")
    st.sidebar.metric("Avg Frequency", f"{rfm_data['Frequency'].mean():.1f}")
    st.sidebar.metric("Avg Monetary", f"${rfm_data['Monetary'].mean():,.0f}")

if __name__ == "__main__":
    main()
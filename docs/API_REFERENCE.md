# 📚 API Reference - Refactored Architecture

## Overview
This document provides comprehensive API documentation for the refactored RFM Customer Analytics Platform's modular components.

## 🎯 Core Pipeline API

### RFMPipeline Class
**Location**: `src/rfm_pipeline.py`

```python
class RFMPipeline:
    """Main orchestrator for RFM analysis pipeline"""
    
    def __init__(self, data_path: str = None, api_key: str = None, output_path: str = None)
    def load_and_prepare_data() -> pd.DataFrame
    def calculate_rfm_metrics() -> pd.DataFrame
    def perform_clustering() -> tuple[pd.DataFrame, pd.DataFrame]
    def generate_ai_recommendations() -> Optional[str]
    def save_results() -> None
    def run_complete_pipeline() -> Dict[str, Any]
    def get_pipeline_status() -> Dict[str, bool]
```

#### Methods

##### `__init__(data_path, api_key, output_path)`
Initialize the RFM Pipeline with configuration.

**Parameters:**
- `data_path` (str, optional): Path to CSV data file
- `api_key` (str, optional): Gemini AI API key
- `output_path` (str, optional): Output directory path

**Returns:** None

##### `load_and_prepare_data()`
Load and prepare the e-commerce data.

**Returns:** `pd.DataFrame` - Clean transaction data

**Raises:** 
- `FileNotFoundError`: If data file not found
- `ValueError`: If data validation fails

##### `calculate_rfm_metrics()`
Calculate RFM metrics and segment customers.

**Returns:** `pd.DataFrame` - RFM data with segments

**Raises:** 
- `ValueError`: If data not loaded

##### `perform_clustering()`
Perform K-means clustering with AI labeling.

**Returns:** `tuple[pd.DataFrame, pd.DataFrame]` - (RFM data with clusters, cluster analysis)

**Raises:** 
- `ValueError`: If RFM data not available

##### `generate_ai_recommendations()`
Generate comprehensive business recommendations using AI.

**Returns:** `Optional[str]` - AI recommendations or None if unavailable

##### `save_results()`
Save analysis results to files.

**Returns:** None

**Side Effects:** Creates CSV file in output directory

##### `run_complete_pipeline()`
Run the complete RFM analysis pipeline.

**Returns:** `Dict[str, Any]` - Complete analysis results
```python
{
    'rfm_data': pd.DataFrame,
    'cluster_analysis': pd.DataFrame,
    'ai_recommendations': str,
    'executive_summary': dict
}
```

##### `get_pipeline_status()`
Get current pipeline execution status.

**Returns:** `Dict[str, bool]` - Status of each pipeline component

---

## 📊 Data Processing API

### DataProcessor Class
**Location**: `src/data_processor.py`

```python
class DataProcessor:
    """Handles data loading, cleaning, and validation"""
    
    def load_and_clean_data(file_path: str) -> pd.DataFrame
    def validate_data(df: pd.DataFrame) -> None
    def preprocess_data(df: pd.DataFrame) -> pd.DataFrame
```

#### Methods

##### `load_and_clean_data(file_path)`
Load CSV data and perform initial cleaning.

**Parameters:**
- `file_path` (str): Path to CSV file

**Returns:** `pd.DataFrame` - Cleaned transaction data

**Data Requirements:**
- Required columns: `CustomerID`, `InvoiceDate`, `Quantity`, `UnitPrice`
- Date format: Parseable by pandas
- Numeric columns: `Quantity`, `UnitPrice`

##### `validate_data(df)`
Validate data quality and structure.

**Parameters:**
- `df` (pd.DataFrame): DataFrame to validate

**Returns:** None

**Raises:** 
- `ValueError`: If required columns missing or data quality issues

##### `preprocess_data(df)`
Preprocess data for RFM analysis.

**Parameters:**
- `df` (pd.DataFrame): Raw transaction data

**Returns:** `pd.DataFrame` - Preprocessed data with calculated fields

---

## 🎯 RFM Analysis API

### RFMAnalyzer Class
**Location**: `src/rfm_analyzer.py`

```python
class RFMAnalyzer:
    """Handles RFM metric calculation and customer segmentation"""
    
    def calculate_rfm_metrics(df: pd.DataFrame) -> pd.DataFrame
    def segment_customers(rfm_df: pd.DataFrame) -> pd.DataFrame
    def calculate_rfm_scores(rfm_df: pd.DataFrame) -> pd.DataFrame
```

#### Methods

##### `calculate_rfm_metrics(df)`
Calculate Recency, Frequency, and Monetary metrics.

**Parameters:**
- `df` (pd.DataFrame): Transaction data

**Returns:** `pd.DataFrame` - RFM metrics per customer
```python
# Output columns:
['CustomerID', 'Recency', 'Frequency', 'Monetary']
```

##### `segment_customers(rfm_df)`
Segment customers based on RFM scores.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM metrics data

**Returns:** `pd.DataFrame` - RFM data with segments

**Segments Created:**
- Champions
- Loyal Customers
- Potential Loyalists
- New Customers
- Promising
- Need Attention
- About to Sleep
- At Risk
- Cannot Lose Them
- Hibernating
- Lost Customers

##### `calculate_rfm_scores(rfm_df)`
Calculate RFM scores using quintile-based scoring.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM metrics

**Returns:** `pd.DataFrame` - RFM data with scores (1-5 scale)

---

## 🔍 Clustering API

### ClusteringEngine Class
**Location**: `src/clustering_engine.py`

```python
class ClusteringEngine:
    """Handles K-means clustering and cluster analysis"""
    
    def perform_clustering(rfm_df: pd.DataFrame, n_clusters: int = 5) -> tuple[pd.DataFrame, pd.DataFrame]
    def find_optimal_clusters(rfm_df: pd.DataFrame, max_clusters: int = 10) -> int
    def generate_cluster_summary(rfm_df: pd.DataFrame) -> str
```

#### Methods

##### `perform_clustering(rfm_df, n_clusters)`
Perform K-means clustering on RFM data.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM metrics data
- `n_clusters` (int, default=5): Number of clusters

**Returns:** `tuple[pd.DataFrame, pd.DataFrame]` - (Clustered data, cluster analysis)

##### `find_optimal_clusters(rfm_df, max_clusters)`
Find optimal number of clusters using elbow method.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM metrics data
- `max_clusters` (int, default=10): Maximum clusters to test

**Returns:** `int` - Optimal number of clusters

##### `generate_cluster_summary(rfm_df)`
Generate statistical summary of clusters.

**Parameters:**
- `rfm_df` (pd.DataFrame): Clustered RFM data

**Returns:** `str` - Formatted cluster summary for AI processing

---

## 🤖 AI Service API

### AIService Class
**Location**: `src/ai_service.py`

```python
class AIService:
    """Handles AI operations using Gemini AI"""
    
    def __init__(api_key: str)
    def generate_cluster_labels(cluster_summary: str) -> Dict[int, str]
    def generate_business_recommendations(data_summary: str, output_file: str = None) -> str
    def _make_ai_request(prompt: str) -> str
```

#### Methods

##### `__init__(api_key)`
Initialize AI service with API key.

**Parameters:**
- `api_key` (str): Gemini AI API key

##### `generate_cluster_labels(cluster_summary)`
Generate business-friendly cluster labels.

**Parameters:**
- `cluster_summary` (str): Statistical cluster summary

**Returns:** `Dict[int, str]` - Mapping of cluster numbers to business labels

**Example Output:**
```python
{
    0: "High-Value Champions",
    1: "Loyal Regulars", 
    2: "At-Risk Customers",
    3: "New Prospects",
    4: "Lost Customers"
}
```

##### `generate_business_recommendations(data_summary, output_file)`
Generate comprehensive business recommendations.

**Parameters:**
- `data_summary` (str): Complete analysis summary
- `output_file` (str, optional): Path to save recommendations

**Returns:** `str` - Comprehensive business recommendations in markdown format

##### `_make_ai_request(prompt)`
Make request to Gemini AI (private method).

**Parameters:**
- `prompt` (str): AI prompt

**Returns:** `str` - AI response

**Raises:** 
- `Exception`: If AI request fails

---

## 📋 Report Generation API

### ReportGenerator Class
**Location**: `src/report_generator.py`

```python
class ReportGenerator:
    """Handles report generation and data summarization"""
    
    def generate_data_summary(rfm_df: pd.DataFrame, cluster_df: pd.DataFrame) -> str
    def generate_executive_summary(rfm_df: pd.DataFrame, cluster_df: pd.DataFrame) -> Dict[str, Any]
    def export_results(rfm_df: pd.DataFrame, output_path: str) -> None
```

#### Methods

##### `generate_data_summary(rfm_df, cluster_df)`
Generate comprehensive data summary for AI processing.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM analysis results
- `cluster_df` (pd.DataFrame): Cluster analysis results

**Returns:** `str` - Formatted data summary

##### `generate_executive_summary(rfm_df, cluster_df)`
Generate executive summary of analysis.

**Parameters:**
- `rfm_df` (pd.DataFrame): RFM analysis results
- `cluster_df` (pd.DataFrame): Cluster analysis results

**Returns:** `Dict[str, Any]` - Executive summary metrics
```python
{
    'total_customers': int,
    'total_revenue': float,
    'segments_created': int,
    'clusters_identified': int,
    'top_segment': str,
    'avg_customer_value': float
}
```

##### `export_results(rfm_df, output_path)`
Export results to CSV file.

**Parameters:**
- `rfm_df` (pd.DataFrame): Results to export
- `output_path` (str): Output file path

**Returns:** None

---

## 🎨 Prompts API

### Prompts Module
**Location**: `src/prompts.py`

```python
# Centralized AI prompts
CLUSTER_LABELING_PROMPT: str
BUSINESS_RECOMMENDATIONS_PROMPT: str

def get_cluster_labeling_prompt(cluster_summary: str) -> str
def get_business_recommendations_prompt(data_summary: str) -> str
```

#### Functions

##### `get_cluster_labeling_prompt(cluster_summary)`
Get formatted prompt for cluster labeling.

**Parameters:**
- `cluster_summary` (str): Cluster statistics

**Returns:** `str` - Formatted AI prompt

##### `get_business_recommendations_prompt(data_summary)`
Get formatted prompt for business recommendations.

**Parameters:**
- `data_summary` (str): Complete analysis summary

**Returns:** `str` - Formatted AI prompt

---

## 🔧 Configuration API

### Config Module
**Location**: `config/config.py`

```python
# Configuration constants
GEMINI_API_KEY: str
DATA_PATH: str
OUTPUT_PATH: str
```

#### Constants

##### `GEMINI_API_KEY`
Gemini AI API key for authentication.

##### `DATA_PATH`
Default path to e-commerce data file.

##### `OUTPUT_PATH`
Default output directory for results.

---

## 📊 Streamlit Integration API

### Main Functions
**Location**: `streamlit_app.py`

```python
@st.cache_resource
def get_pipeline() -> RFMPipeline

@st.cache_data
def load_and_analyze_data() -> tuple[pd.DataFrame, pd.DataFrame]

def get_comprehensive_ai_insights() -> str
def create_charts(rfm_data: pd.DataFrame) -> tuple[go.Figure, ...]
```

#### Cached Functions

##### `get_pipeline()`
Get cached RFM pipeline instance.

**Returns:** `RFMPipeline` - Cached pipeline object

**Cache Type:** `@st.cache_resource` (for non-serializable objects)

##### `load_and_analyze_data()`
Load and analyze data with caching.

**Returns:** `tuple[pd.DataFrame, pd.DataFrame]` - (RFM data, cluster analysis)

**Cache Type:** `@st.cache_data` (for serializable data)

##### `get_comprehensive_ai_insights()`
Get AI insights with file-based caching.

**Returns:** `str` - AI recommendations

##### `create_charts(rfm_data)`
Create interactive Plotly charts.

**Parameters:**
- `rfm_data` (pd.DataFrame): RFM analysis results

**Returns:** `tuple[go.Figure, ...]` - Plotly figure objects

---

## 🚨 Error Handling

### Common Exceptions

#### `ValueError`
Raised when:
- Required data not loaded
- Data validation fails
- Invalid parameters provided

#### `FileNotFoundError`
Raised when:
- Data file not found
- Output directory doesn't exist

#### `Exception` (AI Service)
Raised when:
- AI API request fails
- Invalid API key
- Network connectivity issues

### Error Recovery

#### Graceful Degradation
- AI service failures don't stop pipeline
- Default cluster labels used when AI unavailable
- Cached results used when possible

#### Logging
All components use structured logging:
```python
logger.info("Operation completed successfully")
logger.warning("AI service unavailable, using fallback")
logger.error("Critical error occurred", exc_info=True)
```

---

## 📈 Usage Examples

### Basic Pipeline Usage
```python
from src.rfm_pipeline import RFMPipeline

# Initialize pipeline
pipeline = RFMPipeline()

# Run complete analysis
results = pipeline.run_complete_pipeline()

# Access results
rfm_data = results['rfm_data']
ai_recommendations = results['ai_recommendations']
```

### Component Usage
```python
from src.data_processor import DataProcessor
from src.rfm_analyzer import RFMAnalyzer

# Use individual components
processor = DataProcessor()
analyzer = RFMAnalyzer()

# Process data
data = processor.load_and_clean_data("data.csv")
rfm_data = analyzer.calculate_rfm_metrics(data)
```

### Streamlit Integration
```python
import streamlit as st
from src.rfm_pipeline import RFMPipeline

@st.cache_resource
def get_pipeline():
    return RFMPipeline()

# Use in Streamlit app
pipeline = get_pipeline()
results = pipeline.run_complete_pipeline()
st.dataframe(results['rfm_data'])
```

---

*This API reference reflects the current refactored, modular architecture with comprehensive type hints and error handling.*
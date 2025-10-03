# 🎯 RFM Customer Analytics & AI-Powered Segmentation Platform

> **Advanced Customer Intelligence System** combining RFM Analysis, Machine Learning Clustering, and AI-driven Business Insights for E-commerce Optimization

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-red.svg)](https://streamlit.io)
[![Plotly](https://img.shields.io/badge/Plotly-5.0+-green.svg)](https://plotly.com)
[![Gemini AI](https://img.shields.io/badge/Gemini-AI-orange.svg)](https://ai.google.dev)

## 🚀 Quick Start

### Option 1: Interactive Dashboard (Recommended)
```bash
# Install dependencies
pip install -r requirements.txt

# Launch AI-powered dashboard
streamlit run streamlit_app.py
```

### Option 2: Command Line Analysis
```bash
# Run complete AI pipeline
python main.py
```

## 📊 System Architecture

```mermaid
graph TB
    A[E-commerce Data] --> B[Data Preprocessing]
    B --> C[RFM Calculation]
    C --> D[Customer Segmentation]
    C --> E[K-means Clustering]
    E --> F[AI Cluster Labeling]
    D --> G[Business Intelligence]
    F --> G
    G --> H[Gemini AI Analysis]
    H --> I[Strategic Recommendations]
    
    J[Streamlit Dashboard] --> K[Interactive Visualizations]
    G --> K
    I --> K
    
    style A fill:#e1f5fe
    style H fill:#fff3e0
    style I fill:#f3e5f5
    style K fill:#e8f5e8
```

## 🏗️ Project Structure

```
Project_Shrikar/
├── 📱 streamlit_app.py           # Interactive AI Dashboard
├── 🚀 main.py                    # CLI Pipeline Executor
├── 📋 requirements.txt           # Dependencies
├── 📖 README.md                  # This documentation
├── 🔧 run_streamlit.bat          # Windows batch file to run app
│
├── 🧠 src/                       # Refactored Modular Engine
│   ├── __init__.py               # Package initializer
│   ├── rfm_pipeline.py           # Main Pipeline Orchestrator
│   ├── data_processor.py         # Data Management Component
│   ├── rfm_analyzer.py           # RFM Analytics Component
│   ├── clustering_engine.py      # ML Clustering Component
│   ├── ai_service.py             # AI Integration Component
│   ├── report_generator.py       # Report Generation Component
│   ├── prompts.py                # Centralized AI Prompts
│   └── segment_visualizations.py # Visualization utilities
│
├── 📊 data/                      # Data Repository
│   └── E-Commerce Domain/        # E-commerce datasets
│       ├── E-com_Data.csv                    # Transaction data
│       ├── E-Commerce Domain.ipynb           # Analysis notebooks
│       ├── Updated_E-Commerce Domain.ipynb   # Updated analysis
│       ├── 26th_April_Updated_E-Commerce Domain.ipynb
│       └── E-Commerce Analytics.pptx         # Presentation
│
├── 📈 output/                    # Generated Intelligence
│   └── ai_recommendations.md     # AI-generated insights
│
├── 📚 docs/                      # Comprehensive Documentation
│   ├── API_REFERENCE.md          # Complete API documentation
│   ├── ARCHITECTURE.md           # System architecture guide
│   ├── DEPLOYMENT.md             # Deployment instructions
│   ├── IMPLEMENTATION_GUIDE.md   # Implementation details
│   ├── README_PIPELINE.md        # Pipeline documentation
│   ├── customer_segmentation_insights.md
│   └── executive_summary_campaigns.md
│
├── ⚙️ config/                    # Configuration Management
│   └── config.py                 # Configuration settings
│
├── 🗂️ E-Commerce Domain/         # Additional Resources
└── 📋 Project Documentation/     # Project structure files
    ├── CLEAN_PROJECT_STRUCTURE.md
    └── FINAL_MINIMAL_STRUCTURE.md
```

## 🎯 Core Features

### 🏗️ **Refactored Modular Architecture**
- ✅ **Separation of Concerns** - Each component has single responsibility
- ✅ **Centralized AI Prompts** - All AI interactions in one location
- ✅ **Comprehensive Logging** - Structured logging throughout pipeline
- ✅ **Type Safety** - Full type hints for better IDE support
- ✅ **Error Resilience** - Graceful degradation and fallback mechanisms

### 🔬 **Advanced Analytics Engine**
- ✅ **RFM Analysis** - Recency, Frequency, Monetary value calculation
- ✅ **Smart Segmentation** - Automated customer categorization
- ✅ **ML Clustering** - K-means with optimal cluster detection
- ✅ **AI Labeling** - Gemini AI-powered cluster naming
- ✅ **Predictive CLV** - Customer Lifetime Value estimation

### 🤖 **AI-Powered Intelligence**
- ✅ **Gemini AI Integration** - Advanced business recommendations
- ✅ **Strategic Insights** - Marketing campaign suggestions
- ✅ **Revenue Optimization** - Cross-sell/upsell opportunities
- ✅ **Retention Strategies** - Churn prevention tactics
- ✅ **Implementation Roadmaps** - 3/6/12 month action plans

### 📊 **Interactive Dashboard**
- ✅ **Real-time Visualizations** - Plotly-powered charts
- ✅ **Multi-dimensional Analysis** - 3D RFM scatter plots
- ✅ **Segment Deep-dive** - Customer behavior analysis
- ✅ **Cluster Exploration** - AI-labeled customer groups
- ✅ **Export Capabilities** - CSV download functionality

## 🔄 Data Flow Architecture

```mermaid
sequenceDiagram
    participant U as User
    participant S as Streamlit App
    participant P as RFM Pipeline
    participant ML as ML Engine
    participant AI as Gemini AI
    participant D as Data Store
    
    U->>S: Launch Dashboard
    S->>P: Initialize Pipeline
    P->>D: Load E-commerce Data
    D-->>P: Transaction Records
    
    P->>P: Data Preprocessing
    P->>P: Calculate RFM Metrics
    P->>P: Create Customer Segments
    
    P->>ML: Perform K-means Clustering
    ML-->>P: Cluster Assignments
    
    P->>AI: Generate Cluster Labels
    AI-->>P: Business-friendly Names
    
    P->>AI: Request Business Insights
    AI-->>P: Strategic Recommendations
    
    P->>D: Save Results & Insights
    P-->>S: Analysis Complete
    
    S->>U: Display Interactive Dashboard
    U->>S: Explore Segments & Clusters
    S-->>U: Real-time Visualizations
```

## 🧠 Refactored Component Architecture

### **Modular Component Structure**

```mermaid
graph TB
    A[RFMPipeline - Main Orchestrator] --> B[DataProcessor]
    A --> C[RFMAnalyzer]
    A --> D[ClusteringEngine]
    A --> E[AIService]
    A --> F[ReportGenerator]
    E --> G[Prompts - Centralized AI]
    
    H[Streamlit App] --> A
    I[CLI Main] --> A
    
    style A fill:#e3f2fd
    style E fill:#fff3e0
    style G fill:#f3e5f5
    style H fill:#e8f5e8
```

### **Component Responsibilities**

| Component | Purpose | Key Methods | Dependencies |
|-----------|---------|-------------|-------------|
| `RFMPipeline` | Main orchestrator | `run_complete_pipeline()` | All components |
| `DataProcessor` | Data management | `load_and_clean_data()` | None |
| `RFMAnalyzer` | RFM calculations | `calculate_rfm_metrics()` | None |
| `ClusteringEngine` | ML clustering | `perform_clustering()` | None |
| `AIService` | AI operations | `generate_cluster_labels()` | Prompts |
| `ReportGenerator` | Output generation | `generate_executive_summary()` | None |
| `Prompts` | Centralized AI prompts | `get_cluster_labeling_prompt()` | None |

## 🎨 Dashboard Architecture

```mermaid
graph TB
    subgraph "Streamlit Dashboard"
        A[Header & Metrics]
        B[Tab 1: Overview]
        C[Tab 2: Segments]
        D[Tab 3: Clusters]
        E[Tab 4: AI Insights]
        F[Tab 5: Advanced Analytics]
    end
    
    subgraph "Visualization Engine"
        G[Pie Charts]
        H[Bar Charts]
        I[3D Scatter Plots]
        J[Multi-panel Cluster Views]
        K[Correlation Matrices]
    end
    
    subgraph "AI Intelligence"
        L[Gemini AI API]
        M[Business Recommendations]
        N[Strategic Insights]
        O[Implementation Plans]
    end
    
    B --> G
    B --> H
    B --> I
    C --> G
    D --> J
    E --> L
    L --> M
    M --> N
    N --> O
    F --> K
    
    style A fill:#e3f2fd
    style L fill:#fff8e1
    style M fill:#f3e5f5
```

## 🔧 Technical Implementation

### **Technology Stack**
- **Architecture**: Modular, service-oriented design
- **Frontend**: Streamlit (Interactive Dashboard with caching)
- **Backend**: Python 3.8+ with type hints
- **ML Engine**: Scikit-learn (K-means Clustering)
- **AI Engine**: Google Gemini AI (Business Intelligence)
- **Visualization**: Plotly (Interactive Charts)
- **Data Processing**: Pandas, NumPy
- **Logging**: Structured logging throughout
- **Configuration**: Centralized config management

### **Software Engineering Best Practices**
1. **Separation of Concerns**: Each module has single responsibility
2. **Dependency Injection**: Components receive dependencies via constructor
3. **Error Handling**: Comprehensive exception handling with logging
4. **Type Safety**: Full type annotation for better IDE support
5. **Centralized Prompts**: All AI prompts managed in single location
6. **Graceful Degradation**: System continues with reduced functionality when components fail

## 📈 Business Impact

### **Customer Segmentation**
- **Champions**: High-value loyal customers
- **Loyal Customers**: Consistent purchasers
- **Potential Loyalists**: Growth opportunities
- **At Risk**: Retention candidates
- **Lost Customers**: Win-back targets

### **AI-Generated Insights**
- Marketing campaign strategies
- Customer retention programs
- Revenue optimization tactics
- Product recommendation engines
- Pricing strategy recommendations

## 🚀 Getting Started

### **Prerequisites**
```bash
# Python 3.8 or higher
python --version

# Required packages
pip install streamlit pandas plotly scikit-learn google-generativeai
```

### **Installation**
```bash
# Clone repository
git clone <repository-url>
cd Project_Shrikar

# Install dependencies
pip install -r requirements.txt

# Configure Gemini AI API key
# Update API key in config/config.py
```

### **Usage Examples**

#### **Dashboard Mode**
```bash
# Launch interactive dashboard
streamlit run streamlit_app.py

# Access at: http://localhost:8501
```

#### **CLI Mode**
```bash
# Run complete analysis
python main.py

# Results saved to: output/rfm_clustering_results.csv
# AI insights saved to: output/ai_recommendations.md
```

## 📊 Output & Results

### **Generated Files**
- `rfm_clustering_results.csv` - Complete customer analysis
- `ai_recommendations.md` - Strategic business insights

### **Dashboard Features**
- Real-time customer metrics
- Interactive segment exploration
- AI-powered cluster analysis
- Comprehensive business recommendations
- Export functionality for further analysis

## 🔮 Future Enhancements

### **Enhanced Modularity**
- [ ] **Plugin Architecture** - Dynamic component loading
- [ ] **Service Registry** - Automatic service discovery
- [ ] **Configuration-driven Pipelines** - Runtime pipeline composition

### **Advanced Features**
- [ ] **Real-time Data Integration** - Live database connections
- [ ] **Advanced ML Models** - Deep learning customer prediction
- [ ] **Multi-channel Analytics** - Cross-platform customer journey
- [ ] **Automated Reporting** - Scheduled insight generation
- [ ] **A/B Testing Framework** - Campaign effectiveness measurement

### **Enterprise Capabilities**
- [ ] **Multi-tenant Architecture** - Support for multiple organizations
- [ ] **Advanced Security** - Role-based access control, audit trails
- [ ] **Scalable Deployment** - Kubernetes and container orchestration
- [ ] **Monitoring Dashboard** - Comprehensive system monitoring

---

**Built with ❤️ for Data-Driven Customer Intelligence**
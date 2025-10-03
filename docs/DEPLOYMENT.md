# 🚀 Deployment Guide - Refactored Architecture

## Overview
This guide covers deployment strategies for the refactored RFM Customer Analytics Platform, from local development to production environments.

## 🏗️ Architecture Deployment Overview

### Modular Component Structure
```
Production Deployment
├── RFMPipeline (Main Orchestrator)
├── DataProcessor (Data Layer)
├── RFMAnalyzer (Analytics Layer)
├── ClusteringEngine (ML Layer)
├── AIService (AI Layer)
├── ReportGenerator (Output Layer)
└── Streamlit App (Presentation Layer)
```

## 🔧 Local Development Deployment

### Prerequisites
```bash
# System requirements
Python 3.8+
pip (latest version)
Git

# Optional for advanced features
Docker Desktop
ngrok (for public access)
```

### Quick Setup
```bash
# 1. Clone repository
git clone <repository-url>
cd Project_Shrikar

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp config/config.py.example config/config.py
# Edit config.py with your API keys

# 5. Run application
streamlit run streamlit_app.py
```

### Configuration Setup
```python
# config/config.py
GEMINI_API_KEY = "your-gemini-api-key"
DATA_PATH = "data/E-Commerce Domain/E-com_Data.csv"
OUTPUT_PATH = "output/"

# Optional: Environment variable support
import os
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY', 'your-default-key')
```

### Local Testing
```bash
# Test CLI pipeline
python main.py

# Test individual components
python -m pytest tests/ -v

# Test Streamlit app
streamlit run streamlit_app.py --server.port 8501
```

## 🌐 Public Access Deployment

### Option 1: Streamlit Cloud (Recommended)
```yaml
# .streamlit/config.toml
[server]
port = 8501
enableCORS = false
enableXsrfProtection = false

[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
```

**Deployment Steps:**
1. Push code to GitHub repository
2. Connect to Streamlit Cloud
3. Configure secrets in Streamlit Cloud dashboard
4. Deploy with automatic updates

### Option 2: ngrok Tunneling
```bash
# Install ngrok
# Download from https://ngrok.com/

# Run Streamlit locally
streamlit run streamlit_app.py

# In another terminal, create tunnel
ngrok http 8501

# Access via provided ngrok URL
```

### Option 3: Cloudflare Tunnel
```bash
# Install cloudflared
# Download from https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/

# Run Streamlit
streamlit run streamlit_app.py

# Create tunnel
cloudflared tunnel --url http://localhost:8501
```

## 🐳 Docker Deployment

### Dockerfile
```dockerfile
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create output directory
RUN mkdir -p output

# Expose port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health || exit 1

# Run application
CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Docker Compose
```yaml
# docker-compose.yml
version: '3.8'

services:
  rfm-analytics:
    build: .
    ports:
      - "8501:8501"
    environment:
      - GEMINI_API_KEY=${GEMINI_API_KEY}
      - DATA_PATH=/app/data/E-Commerce Domain/E-com_Data.csv
      - OUTPUT_PATH=/app/output/
    volumes:
      - ./data:/app/data:ro
      - ./output:/app/output
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8501/_stcore/health"]
      interval: 30s
      timeout: 10s
      retries: 3
```

### Build and Run
```bash
# Build image
docker build -t rfm-analytics .

# Run container
docker run -p 8501:8501 \
  -e GEMINI_API_KEY="your-api-key" \
  -v $(pwd)/data:/app/data:ro \
  -v $(pwd)/output:/app/output \
  rfm-analytics

# Or use docker-compose
docker-compose up -d
```

## ☁️ Cloud Platform Deployment

### AWS Deployment

#### ECS Fargate
```json
{
  "family": "rfm-analytics",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "512",
  "memory": "1024",
  "executionRoleArn": "arn:aws:iam::account:role/ecsTaskExecutionRole",
  "containerDefinitions": [
    {
      "name": "rfm-analytics",
      "image": "your-account.dkr.ecr.region.amazonaws.com/rfm-analytics:latest",
      "portMappings": [
        {
          "containerPort": 8501,
          "protocol": "tcp"
        }
      ],
      "environment": [
        {
          "name": "GEMINI_API_KEY",
          "value": "your-api-key"
        }
      ],
      "logConfiguration": {
        "logDriver": "awslogs",
        "options": {
          "awslogs-group": "/ecs/rfm-analytics",
          "awslogs-region": "us-east-1",
          "awslogs-stream-prefix": "ecs"
        }
      }
    }
  ]
}
```

#### EC2 Deployment
```bash
# Launch EC2 instance (Ubuntu 20.04)
# Connect via SSH

# Install Docker
sudo apt update
sudo apt install docker.io docker-compose -y
sudo systemctl start docker
sudo systemctl enable docker

# Clone and deploy
git clone <repository-url>
cd Project_Shrikar
sudo docker-compose up -d

# Configure reverse proxy (nginx)
sudo apt install nginx -y
# Configure nginx to proxy to localhost:8501
```

### Google Cloud Platform

#### Cloud Run
```yaml
# cloudbuild.yaml
steps:
  - name: 'gcr.io/cloud-builders/docker'
    args: ['build', '-t', 'gcr.io/$PROJECT_ID/rfm-analytics', '.']
  - name: 'gcr.io/cloud-builders/docker'
    args: ['push', 'gcr.io/$PROJECT_ID/rfm-analytics']
  - name: 'gcr.io/cloud-builders/gcloud'
    args:
      - 'run'
      - 'deploy'
      - 'rfm-analytics'
      - '--image'
      - 'gcr.io/$PROJECT_ID/rfm-analytics'
      - '--platform'
      - 'managed'
      - '--region'
      - 'us-central1'
      - '--allow-unauthenticated'
      - '--port'
      - '8501'
```

#### Deployment Commands
```bash
# Build and deploy to Cloud Run
gcloud builds submit --config cloudbuild.yaml

# Set environment variables
gcloud run services update rfm-analytics \
  --set-env-vars GEMINI_API_KEY="your-api-key" \
  --region us-central1
```

### Azure Deployment

#### Container Instances
```bash
# Create resource group
az group create --name rfm-analytics-rg --location eastus

# Deploy container
az container create \
  --resource-group rfm-analytics-rg \
  --name rfm-analytics \
  --image your-registry/rfm-analytics:latest \
  --dns-name-label rfm-analytics-app \
  --ports 8501 \
  --environment-variables GEMINI_API_KEY="your-api-key" \
  --cpu 1 \
  --memory 2
```

## 🔒 Security Configuration

### Environment Variables
```bash
# Production environment variables
export GEMINI_API_KEY="your-production-api-key"
export DATA_PATH="/secure/data/path/E-com_Data.csv"
export OUTPUT_PATH="/secure/output/path/"
export LOG_LEVEL="INFO"
export STREAMLIT_SERVER_ENABLE_CORS="false"
export STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION="true"
```

### Secrets Management

#### AWS Secrets Manager
```python
# config/aws_secrets.py
import boto3
import json

def get_secret(secret_name, region_name="us-east-1"):
    session = boto3.session.Session()
    client = session.client(
        service_name='secretsmanager',
        region_name=region_name
    )
    
    try:
        get_secret_value_response = client.get_secret_value(
            SecretId=secret_name
        )
        secret = json.loads(get_secret_value_response['SecretString'])
        return secret
    except Exception as e:
        logger.error(f"Error retrieving secret: {e}")
        raise

# Usage in config
secrets = get_secret("rfm-analytics-secrets")
GEMINI_API_KEY = secrets.get("GEMINI_API_KEY")
```

#### Docker Secrets
```yaml
# docker-compose.yml with secrets
version: '3.8'

services:
  rfm-analytics:
    build: .
    ports:
      - "8501:8501"
    secrets:
      - gemini_api_key
    environment:
      - GEMINI_API_KEY_FILE=/run/secrets/gemini_api_key

secrets:
  gemini_api_key:
    file: ./secrets/gemini_api_key.txt
```

### SSL/TLS Configuration

#### Nginx Reverse Proxy
```nginx
# /etc/nginx/sites-available/rfm-analytics
server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name your-domain.com;
    
    ssl_certificate /path/to/certificate.crt;
    ssl_certificate_key /path/to/private.key;
    
    location / {
        proxy_pass http://localhost:8501;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket support for Streamlit
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
```

## 📊 Monitoring and Logging

### Application Monitoring
```python
# monitoring/health_check.py
from src.rfm_pipeline import RFMPipeline
import logging
import json
from datetime import datetime

def health_check():
    """Application health check"""
    try:
        pipeline = RFMPipeline()
        status = pipeline.get_pipeline_status()
        
        return {
            "status": "healthy",
            "timestamp": datetime.now().isoformat(),
            "components": status,
            "version": "1.0.0"
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "timestamp": datetime.now().isoformat(),
            "error": str(e)
        }

# Add to Streamlit app
@st.cache_data(ttl=60)
def get_health_status():
    return health_check()
```

### Logging Configuration
```python
# config/logging_config.py
import logging
import logging.handlers
import os

def setup_production_logging():
    """Setup production logging configuration"""
    
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    
    # Configure root logger
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            # File handler with rotation
            logging.handlers.RotatingFileHandler(
                'logs/rfm_analytics.log',
                maxBytes=10*1024*1024,  # 10MB
                backupCount=5
            ),
            # Console handler
            logging.StreamHandler()
        ]
    )
    
    # Set specific log levels
    logging.getLogger('streamlit').setLevel(logging.WARNING)
    logging.getLogger('urllib3').setLevel(logging.WARNING)
```

### Metrics Collection
```python
# monitoring/metrics.py
import time
import psutil
from functools import wraps

class MetricsCollector:
    def __init__(self):
        self.metrics = {}
    
    def track_execution_time(self, func_name, execution_time):
        if func_name not in self.metrics:
            self.metrics[func_name] = []
        self.metrics[func_name].append(execution_time)
    
    def get_system_metrics(self):
        return {
            "cpu_percent": psutil.cpu_percent(),
            "memory_percent": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent
        }
    
    def get_performance_summary(self):
        summary = {}
        for func_name, times in self.metrics.items():
            summary[func_name] = {
                "avg_time": sum(times) / len(times),
                "max_time": max(times),
                "min_time": min(times),
                "call_count": len(times)
            }
        return summary

# Global metrics collector
metrics_collector = MetricsCollector()

def track_performance(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        
        execution_time = end_time - start_time
        metrics_collector.track_execution_time(func.__name__, execution_time)
        
        return result
    return wrapper
```

## 🔄 CI/CD Pipeline

### GitHub Actions
```yaml
# .github/workflows/deploy.yml
name: Deploy RFM Analytics

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      
      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.9'
      
      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest
      
      - name: Run tests
        run: pytest tests/ -v
      
      - name: Run linting
        run: |
          pip install flake8
          flake8 src/ --max-line-length=100

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    
    steps:
      - uses: actions/checkout@v3
      
      - name: Build Docker image
        run: docker build -t rfm-analytics .
      
      - name: Deploy to production
        run: |
          # Add your deployment commands here
          echo "Deploying to production..."
```

### Automated Testing
```bash
# scripts/run_tests.sh
#!/bin/bash

echo "Running RFM Analytics Test Suite..."

# Unit tests
echo "Running unit tests..."
python -m pytest tests/unit/ -v

# Integration tests
echo "Running integration tests..."
python -m pytest tests/integration/ -v

# End-to-end tests
echo "Running e2e tests..."
python -m pytest tests/e2e/ -v

# Code quality checks
echo "Running code quality checks..."
flake8 src/ --max-line-length=100
black --check src/
mypy src/

echo "All tests completed!"
```

## 📈 Performance Optimization

### Production Optimizations
```python
# config/production_config.py
import os

class ProductionConfig:
    # Streamlit optimizations
    STREAMLIT_SERVER_MAX_UPLOAD_SIZE = 200  # MB
    STREAMLIT_SERVER_ENABLE_CORS = False
    STREAMLIT_SERVER_ENABLE_XSRF_PROTECTION = True
    
    # Caching optimizations
    CACHE_TTL = 3600  # 1 hour
    MAX_CACHE_ENTRIES = 100
    
    # Performance settings
    PANDAS_COMPUTE_ENGINE = "numba"  # If available
    NUMPY_THREADS = os.cpu_count()
    
    # Memory management
    MAX_MEMORY_USAGE = "2GB"
    GARBAGE_COLLECTION_THRESHOLD = 1000
```

### Resource Limits
```yaml
# kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: rfm-analytics
spec:
  replicas: 2
  selector:
    matchLabels:
      app: rfm-analytics
  template:
    metadata:
      labels:
        app: rfm-analytics
    spec:
      containers:
      - name: rfm-analytics
        image: rfm-analytics:latest
        ports:
        - containerPort: 8501
        resources:
          requests:
            memory: "512Mi"
            cpu: "250m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
        env:
        - name: GEMINI_API_KEY
          valueFrom:
            secretKeyRef:
              name: rfm-secrets
              key: gemini-api-key
```

## 🚨 Troubleshooting

### Common Issues

#### Memory Issues
```python
# Memory optimization for large datasets
def optimize_memory_usage():
    import gc
    
    # Force garbage collection
    gc.collect()
    
    # Optimize pandas memory usage
    pd.options.mode.copy_on_write = True
    
    # Use categorical data types for string columns
    for col in df.select_dtypes(include=['object']):
        if df[col].nunique() < 50:  # Threshold for categorical
            df[col] = df[col].astype('category')
```

#### Performance Issues
```python
# Performance monitoring and optimization
def monitor_performance():
    import psutil
    import time
    
    start_time = time.time()
    start_memory = psutil.virtual_memory().percent
    
    # Your code here
    
    end_time = time.time()
    end_memory = psutil.virtual_memory().percent
    
    logger.info(f"Execution time: {end_time - start_time:.2f}s")
    logger.info(f"Memory usage change: {end_memory - start_memory:.2f}%")
```

#### AI Service Issues
```python
# Robust AI service handling
def handle_ai_service_errors():
    try:
        # AI service call
        result = ai_service.generate_recommendations(data)
        return result
    except Exception as e:
        logger.error(f"AI service error: {e}")
        
        # Fallback to cached results
        cached_result = load_cached_recommendations()
        if cached_result:
            logger.info("Using cached AI recommendations")
            return cached_result
        
        # Final fallback
        logger.warning("AI service unavailable, using default recommendations")
        return generate_default_recommendations()
```

### Debugging Tools
```python
# Debug mode configuration
def enable_debug_mode():
    import logging
    
    # Enable debug logging
    logging.getLogger().setLevel(logging.DEBUG)
    
    # Streamlit debug mode
    os.environ['STREAMLIT_SERVER_HEADLESS'] = 'false'
    os.environ['STREAMLIT_BROWSER_GATHER_USAGE_STATS'] = 'false'
    
    # Add debug information to UI
    st.sidebar.header("🐛 Debug Information")
    st.sidebar.json(get_debug_info())

def get_debug_info():
    return {
        "python_version": sys.version,
        "streamlit_version": st.__version__,
        "pandas_version": pd.__version__,
        "memory_usage": psutil.virtual_memory().percent,
        "cpu_usage": psutil.cpu_percent()
    }
```

---

## 📋 Deployment Checklist

### Pre-deployment
- [ ] All tests passing
- [ ] Configuration validated
- [ ] Security review completed
- [ ] Performance testing done
- [ ] Documentation updated

### Deployment
- [ ] Environment variables configured
- [ ] Secrets properly managed
- [ ] SSL/TLS certificates installed
- [ ] Monitoring configured
- [ ] Backup strategy implemented

### Post-deployment
- [ ] Health checks passing
- [ ] Monitoring alerts configured
- [ ] Performance metrics baseline established
- [ ] User access verified
- [ ] Documentation updated with deployment details

---

*This deployment guide covers all aspects of deploying the refactored RFM Customer Analytics Platform from development to production environments.*
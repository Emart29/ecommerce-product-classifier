# 🚀 E-Commerce Product Classifier (Production-Ready)

[![CI/CD Pipeline](https://github.com/Emart29/ecommerce-product-classifier/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/Emart29/ecommerce-product-classifier/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/downloads/release/python-3110/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109.0-009688.svg?style=flat&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-18.2.0-61DAFB.svg?style=flat&logo=React&logoColor=black)](https://reactjs.org/)

A professional, production-grade Machine Learning system for classifying e-commerce products into 19 distinct categories using a fine-tuned **DistilBERT** model. This end-to-end platform integrates model serving, real-time observability, and a modern analytics dashboard.

## 🔗 Project Links
- **Repository**: [github.com/Emart29/ecommerce-product-classifier](https://github.com/Emart29/ecommerce-product-classifier)
- **LinkedIn**: [linkedin.com/in/nwangumaemmanuel](https://www.linkedin.com/in/nwangumaemmanuel)
- **Email**: [nwangumaemmanuel29@gmail.com](mailto:nwangumaemmanuel29@gmail.com)

## 📊 Model Performance
Fine-tuned on 50k Amazon product samples, the model achieves robust performance across a diverse range of categories.

| Metric | Value |
| :--- | :--- |
| **Accuracy** | 68.3% |
| **F1 Score (Macro)** | 0.641 |
| **Precision** | 0.643 |
| **Recall** | 0.683 |

### 🏆 Top Performing Categories
- **Digital Music**: 97.2% F1
- **Amazon Fashion**: 85.8% F1
- **Musical Instruments**: 84.5% F1
- **Automotive**: 84.1% F1

## ✨ Key Features

### 🛠️ Backend System (FastAPI)
- **High-Performance Serving**: Asynchronous API endpoints for single and batch predictions.
- **Robust Validation**: Strict input/output schema enforcement using Pydantic v2.
- **Automated Logging**: Comprehensive logging of inference requests, latency, and confidence scores.

### 📈 Monitoring & Observability
- **Data Drift Detection**: Integrated **Evidently AI** to monitor distribution shifts between training and production data using PSI (Population Stability Index).
- **Performance Tracking**: Persistent SQLite-based logging of every prediction with rolling metric calculations.
- **A/B Testing Infrastructure**: Statistical framework (Chi-square) for comparing model versions and verifying improvement significance.

### 💻 Analytics Dashboard (React)
- **Real-time Visualization**: Dynamic charts for accuracy, confidence trends, and inference latency.
- **Model Interface**: Interactive playground for testing the model with live inputs.
- **Health Monitoring**: Visual indicators for data drift status and system health.
- **Category Insights**: Detailed per-category performance breakdown.

## 🏗️ System Architecture
```mermaid
graph TD
    User((User)) -->|HTTP POST| API[FastAPI Backend]
    API -->|Inference| Model[DistilBERT Classifier]
    API -->|Log| DB[(SQLite Predictions DB)]
    DB -->|Metrics| Monitor[Performance Tracker]
    API -->|Sync| Drift[Evidently AI Drift Detector]
    Drift -->|Report| Dashboard[React Dashboard]
    Monitor -->|Real-time Data| Dashboard
```

## 🛠️ Tech Stack
- **ML/DS**: PyTorch, HuggingFace Transformers, Scikit-learn, Evidently AI, Pandas, NumPy
- **Backend**: FastAPI, Uvicorn, SQLAlchemy, Pydantic
- **Frontend**: React (Vite), Tailwind CSS v4, Chart.js, Lucide-Icons
- **DevOps/Testing**: Docker, Docker Compose, Pytest, GitHub Actions

## 🚀 Quick Start

### 📋 Prerequisites
- Python 3.11+
- Node.js 20+ (for dashboard)
- Docker (optional)

### ⚙️ Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/Emart29/ecommerce-product-classifier.git
   cd ecommerce-product-classifier
   ```

2. **Setup Python environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Setup Logic**:
   ```bash
   # Initialize data directories
   mkdir -p data/monitoring/drift_reports
   ```

### 🖥️ Running the Application

1. **Start the API Server**:
   ```bash
   python -m src.api.main
   ```
   *The API will be live at `http://localhost:8000`. Explore the Swagger UI at `/docs`.*

2. **Start the React Dashboard**:
   ```bash
   cd frontend
   npm install
   npm run dev
   ```
   *The dashboard will be live at `http://localhost:5173`.*

### 🧪 Running Tests
```bash
# General tests
PYTHONPATH=. pytest tests/ -v

# Monitoring specific tests
PYTHONPATH=. pytest tests/test_monitoring.py -v
```

## 📁 Project Structure
- `src/`: Core logic (API, monitoring, utilities).
- `frontend/`: React-based observability dashboard.
- `models/`: Pre-trained model weights, config, and Model Card.
- `data/`: Processed training data and monitoring databases.
- `scripts/`: Development utilities for data generation and evaluation.
- `tests/`: Comprehensive test suite.

## 🤝 Contributing
Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on branch naming, code style, and testing.

## 📝 License
Distributed under the MIT License. See `LICENSE` for more information.

---
**Nwanguma Emmanuel**  
[LinkedIn](https://www.linkedin.com/in/nwangumaemmanuel) | [GitHub](https://github.com/Emart29) | [Email](mailto:nwangumaemmanuel29@gmail.com)

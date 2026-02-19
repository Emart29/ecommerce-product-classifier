<div align="center">

# 🛒 E-Commerce Product Classifier

**Production-ready ML system for classifying e-commerce products into 19 categories using fine-tuned DistilBERT.**

[![CI/CD Pipeline](https://github.com/Emart29/ecommerce-product-classifier/actions/workflows/ci.yml/badge.svg)](https://github.com/Emart29/ecommerce-product-classifier/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-Vite-61DAFB.svg)](https://vitejs.dev)

[**Live Demo**](#quick-start) · [**API Docs**](http://localhost:8000/docs) · [**LinkedIn**](https://linkedin.com/in/nwangumaemmanuel) · [**Email**](mailto:nwangumaemmanuel29@gmail.com)

</div>

---

## Overview

This project is an end-to-end, production-grade Machine Learning platform that classifies e-commerce product listings into **19 distinct categories**. It combines a fine-tuned DistilBERT model with a high-performance FastAPI backend, real-time data drift detection via Evidently AI, and an interactive React analytics dashboard — all containerized and deployable out of the box.

## System Architecture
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

---

## Model Performance

Fine-tuned on **50,000 Amazon product samples** across 19 categories.

| Metric | Score |
|---|---|
| Accuracy | 68.3% |
| F1 Score (Macro) | 0.641 |
| Precision | 0.643 |
| Recall | 0.683 |

**Top-Performing Categories:**

| Category | F1 Score |
|---|---|
| 🎵 Digital Music | 97.2% |
| 👗 Amazon Fashion | 85.8% |
| 🎸 Musical Instruments | 84.5% |
| 🚗 Automotive | 84.1% |

---

## Features

### 🛠️ Backend (FastAPI)
- **High-performance serving** — Asynchronous endpoints for single and batch predictions
- **Strict validation** — Input/output schema enforcement with Pydantic v2
- **Automated logging** — Every inference request is logged with latency and confidence score

### 📈 Monitoring & Observability
- **Data drift detection** — Evidently AI monitors distribution shifts using Population Stability Index (PSI)
- **Performance tracking** — SQLite-backed persistent logging with rolling metric calculations
- **A/B testing infrastructure** — Chi-square statistical framework for comparing model versions

### 💻 Analytics Dashboard (React)
- **Real-time charts** — Accuracy trends, confidence distribution, and inference latency
- **Model playground** — Interactive interface for live predictions
- **Health monitoring** — Visual indicators for drift status and system health
- **Category insights** — Per-category performance breakdown

---

## Tech Stack

| Layer | Technologies |
|---|---|
| **ML / DS** | PyTorch, HuggingFace Transformers, Scikit-learn, Evidently AI, Pandas, NumPy |
| **Backend** | FastAPI, Uvicorn, SQLAlchemy, Pydantic v2 |
| **Frontend** | React (Vite), Tailwind CSS v4, Chart.js, Lucide Icons |
| **DevOps** | Docker, Docker Compose, Pytest, GitHub Actions |

---

## Quick Start

### Prerequisites

- Python 3.11+
- Node.js 20+ (for the dashboard)
- Docker (optional, for containerized deployment)

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/Emart29/ecommerce-product-classifier.git
cd ecommerce-product-classifier
```

**2. Set up the Python environment**
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**3. Initialize data directories**
```bash
mkdir -p data/monitoring/drift_reports
```

### Running the Application

**Start the API server**
```bash
python -m src.api.main
```
The API will be live at `http://localhost:8000`. Swagger UI is available at `/docs`.

**Start the React dashboard**
```bash
cd frontend
npm install
npm run dev
```
The dashboard will be live at `http://localhost:5173`.

### Docker (Optional)

```bash
docker-compose up --build
```

---

## Running Tests

```bash
# Full test suite
PYTHONPATH=. pytest tests/ -v

# Monitoring-specific tests
PYTHONPATH=. pytest tests/test_monitoring.py -v
```

---

## Project Structure

```
ecommerce-product-classifier/
├── src/                    # Core application logic
│   └── api/                # FastAPI routes, schemas, inference
├── frontend/               # React analytics dashboard
├── models/                 # Fine-tuned model weights & config
├── data/                   # Training data & SQLite monitoring DB
├── scripts/                # Data generation & evaluation utilities
├── tests/                  # Pytest test suite
├── .github/workflows/      # CI/CD pipeline definitions
├── docker-compose.yml
├── Dockerfile
├── params.yaml
└── requirements.txt
```

---

## API Reference

### `POST /predict`
Classify a single product listing.

```json
{
  "title": "Acoustic Guitar Starter Pack with Tuner and Bag"
}
```

**Response:**
```json
{
  "category": "Musical Instruments",
  "confidence": 0.921,
  "latency_ms": 42.3
}
```

### `POST /predict/batch`
Classify multiple products in a single request. Accepts an array of product objects.

Full interactive documentation is available at `/docs` when the server is running.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on branch naming, code style, commit conventions, and the pull request process.

---

## License

Distributed under the MIT License. See [LICENSE](LICENSE) for details.

---

<div align="center">

**Built by [Nwanguma Emmanuel](https://linkedin.com/in/nwangumaemmanuel)**

[LinkedIn](https://linkedin.com/in/nwangumaemmanuel) · [GitHub](https://github.com/Emart29) · [Email](mailto:nwangumaemmanuel29@gmail.com)

</div>

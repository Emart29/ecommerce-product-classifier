# System Architecture: E-Commerce Product Classifier

## 📌 High-Level Overview
This project is built using a modular, decoupled architecture that follows modern MLOps best practices. The system is divided into four primary layers: the **Modeling Layer**, the **Serving Layer**, the **Observability Layer**, and the **User Interface**.

## 🏗️ Architectural Diagram
```mermaid
graph LR
    subgraph Frontend [React Dashboard]
        UI[Vite/React UI]
        CH[Chart.js Visualization]
    end

    subgraph Serving [Serving Layer]
        API[FastAPI API]
        PTH[Pydantic Validation]
    end

    subgraph ML [Modeling Layer]
        BT[DistilBERT Model]
        TK[Tokenizer]
    end

    subgraph Monitor [Observability Layer]
        SQL[(SQLite DB)]
        EVD[Evidently AI]
        TRK[Performance Tracker]
    end

    UI <--> Serving
    Serving <--> ML
    Serving -- Logs --> SQL
    TRK -- Metrics --> UI
    EVD -- Drift Reports --> UI
```

## 🧩 Components Detail

### 1. Modeling Layer (DistilBERT)
- **Engine**: PyTorch-based sequence classifier.
- **Optimization**: Fine-tuned on the Amazon Product dataset.
- **Vocabulary**: 19 categories (Digital Music, Fashion, Books, etc.).
- **Metadata**: [Model Card](../models/distilbert-v1/MODEL_CARD.md).

### 2. Serving Layer (FastAPI)
- **Asynchronous I/O**: Leveraging `asyncio` for non-blocking inference.
- **Lifespan Management**: Modern FastAPI lifespan handlers for model loading.
- **Dynamic Routing**: Separate routers for predictions and monitoring telemetry.

### 3. Observability Layer (MLOps)
- **Persistence**: SQLite database tracks every prediction ID, timestamp, confidence, and latency.
- **Data Drift**: Using **Evidently AI** to compare the reference (training distribution) with the current production data samples.
- **Metrics Engine**: Real-time calculation of Accuracy, F1-Macro, Precision, and Recall using Scikit-learn.
- **A/B Testing**: Traffic splitting logic allows for testing challenger models against the stable baseline.

### 4. UI Layer (React Dashboard)
- **Build Tool**: Vite (Ultra-fast HMR).
- **Styling**: Tailwind CSS v4 (JIT engine).
- **Interconnect**: Axios-based proxying to avoid CORS and simplify integration.

## 🔄 Data Lifecycle
1. **Request**: A user sends product text to `/predict`.
2. **Inference**: The API tokenizes and passes the text to DistilBERT.
3. **Logging**: The result (label, confidence, latency) is persisted to SQLite.
4. **Trigger**: Every N requests, the **Drift Detector** evaluates the recent data distribution.
5. **Visualization**: The React dashboard polls the `/monitoring/dashboard-data` endpoint to update UI components.

## 🚀 Deployment Strategy
- **Containerization**: Multi-stage `Dockerfile` to produce lean, performance-optimized images.
- **Orchestration**: `docker-compose.yml` links the API and provides volume persistence for the monitoring database.
- **CI/CD**: GitHub Actions automatically runs linters, unit tests, and builds the frontend on every push.

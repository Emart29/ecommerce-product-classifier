# Portfolio Project: Production ML System – E-Commerce Product Classifier

## 👤 Author: Nwanguma Emmanuel
- **LinkedIn**: [linkedin.com/in/nwangumaemmanuel](https://www.linkedin.com/in/nwangumaemmanuel)
- **GitHub**: [github.com/Emart29](https://github.com/Emart29)
- **Email**: [nwangumaemmanuel29@gmail.com](mailto:nwangumaemmanuel29@gmail.com)

---

## 📌 Executive Summary
Designed and developed a production-ready Machine Learning system that classifies e-commerce products into 19 categories using a fine-tuned **DistilBERT** model. This project stands out by moving beyond a simple "model file" to a fully integrated, containerized platform featuring real-time observability, drift detection, and a professional analytics dashboard.

## 🛠️ Key Technical Achievements

### 1. High-Performance Model Serving
Implemented a **FastAPI** backend that serves a fine-tuned **DistilBERT** model (Transformers/PyTorch).
- **Asynchronous Processing**: Handles concurrent inference requests with minimal latency.
- **Batching**: Optimized endpoints for bulk classification of product catalogs.
- **Validation**: Strict schema enforcement using Pydantic v2.

### 2. Full-Lifecycle Observability
Built a custom monitoring stack to ensure the model remains reliable in production.
- **Data Drift Detection**: Used **Evidently AI** to compare production data against training references, calculating **PSI (Population Stability Index)** to detect distributional shifts.
- **Performance Tracking**: Custom SQLite engine logs every prediction, calculating rolling accuracy and F1 scores in real-time.
- **A/B Testing Framework**: Designed an experiment infrastructure to compare model versions using statistical significance (Chi-square) tests.

### 3. Professional Frontend Dashboard
Developed a sophisticated React dashboard using **Vite** and **Tailwind CSS v4**.
- **Data Visualization**: Integrated **Chart.js** for real-time performance and latency monitoring.
- **Model Playground**: Interactive UI for stakeholders to test the model on live data.
- **Insightful UI**: Detailed category breakdown showing where the model excels (e.g., 97.2% F1 on Music) and where it needs improvement.

## 📈 Model Performance Breakdown
The model was fine-tuned on 50,000 Amazon product samples.

- **Overall Accuracy**: 68.3%
- **Macro F1 Score**: 0.641
- **Top Category (Digital Music)**: 97.2% F1
- **Fashion & Automotive**: >84% F1

## 🧰 Technology Stack
- **Languages**: Python 3.11, JavaScript (React)
- **ML Frameworks**: PyTorch, HuggingFace Transformers, Scikit-learn
- **API Framework**: FastAPI, Pydantic, SQLAlchemy
- **Observability**: Evidently AI, SQLite
- **UI/UX**: React, Vite, Tailwind CSS, Chart.js, Lucide-Icons
- **DevOps**: Docker, Docker Compose, Pytest, GitHub Actions

## 🚀 Impact & Outcomes
This project demonstrates end-to-end expertise in the **MLOps lifecycle**:
- **Data Engineering**: Processing and cleaning large-scale product datasets.
- **Model Engineering**: Fine-tuning SOTA transformer models.
- **Backend Engineering**: Building scalable, asynchronous web services.
- **Frontend Engineering**: Crafting intuitive dashboards for technical observability.
- **DevOps**: Implementing CI/CD pipelines and containerization for seamless deployment.

---
*For a deep dive into the code, visit the [GitHub Repository](https://github.com/Emart29/ecommerce-product-classifier).*

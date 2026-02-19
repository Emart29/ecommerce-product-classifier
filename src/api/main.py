from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Optional
import torch
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import pandas as pd
from pathlib import Path
import logging
from datetime import datetime
import os

from src.api.monitoring_routes import router as monitoring_router
from src.monitoring.performance_tracker import PerformanceTracker

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Modern lifespan handler replacing deprecated on_event('startup')."""
    await load_model()
    performance_tracker.init_database()
    logger.info("Application startup complete.")
    yield
    logger.info("Application shutdown.")

# Initialize FastAPI app
app = FastAPI(
    title="E-Commerce Product Classifier API",
    description="Production-ready product classification with DistilBERT",
    version="1.0.0",
    lifespan=lifespan
)

# Initialize performance tracker
performance_tracker = PerformanceTracker()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model
model = None
tokenizer = None
label_mapping = None
device = None

# Configuration
MODEL_PATH = Path("models/distilbert-v1")
LABEL_MAPPING_PATH = Path("data/processed/label_mapping.csv")
DRIFT_REPORTS_PATH = Path("data/monitoring/drift_reports")
MAX_LENGTH = 128

# Ensure directories exist
DRIFT_REPORTS_PATH.mkdir(parents=True, exist_ok=True)

# Mount static files for drift reports
app.mount("/monitoring/drift/report", StaticFiles(directory=str(DRIFT_REPORTS_PATH)), name="drift_reports")

# Include monitoring router
app.include_router(monitoring_router, prefix="/monitoring", tags=["monitoring"])

# Request/Response models
class PredictionRequest(BaseModel):
    text: str = Field(..., description="Product title/description", min_length=3)
    
class BatchPredictionRequest(BaseModel):
    texts: List[str] = Field(..., description="List of product texts", min_length=1, max_length=32)

class PredictionResponse(BaseModel):
    text: str
    category: str
    confidence: float
    label: int
    processing_time_ms: float

class BatchPredictionResponse(BaseModel):
    predictions: List[PredictionResponse]
    total_processing_time_ms: float

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    device: str
    categories: int




async def load_model():
    """Load model and tokenizer on startup"""
    global model, tokenizer, label_mapping, device
    
    try:
        logger.info("Loading model...")
        
        # Check if model exists
        if not MODEL_PATH.exists():
            logger.error(f"Model not found at {MODEL_PATH}")
            # Don't raise here, allow app to start but with model_loaded=False
            return
        
        # Load label mapping
        if not LABEL_MAPPING_PATH.exists():
            logger.error(f"Label mapping not found at {LABEL_MAPPING_PATH}")
            return
        
        label_mapping = pd.read_csv(LABEL_MAPPING_PATH)
        logger.info(f"Loaded {len(label_mapping)} categories")
        
        # Set device
        device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        logger.info(f"Using device: {device}")
        
        # Load tokenizer and model
        tokenizer = AutoTokenizer.from_pretrained(str(MODEL_PATH))
        model = AutoModelForSequenceClassification.from_pretrained(str(MODEL_PATH))
        model = model.to(device)
        model.eval()
        
        logger.info("✅ Model loaded successfully!")
        
    except Exception as e:
        logger.error(f"Error loading model: {e}")


def predict_text(text: str) -> tuple:
    """
    Predict category for a single text
    
    Returns:
        (category, confidence, label, processing_time_ms)
    """
    start_time = datetime.now()
    
    if model is None or tokenizer is None:
        raise RuntimeError("Model or Tokenizer not loaded")
        
    # Tokenize
    inputs = tokenizer(
        text,
        return_tensors='pt',
        truncation=True,
        padding='max_length',
        max_length=MAX_LENGTH
    )
    inputs = {k: v.to(device) for k, v in inputs.items()}
    
    # Predict
    with torch.no_grad():
        outputs = model(**inputs)
    
    # Get probabilities
    probabilities = torch.nn.functional.softmax(outputs.logits, dim=-1)
    predicted_label = torch.argmax(probabilities, dim=-1).item()
    confidence = probabilities[0][predicted_label].item()
    
    # Get category name
    category = label_mapping[label_mapping['label'] == predicted_label]['category'].values[0]
    
    # Calculate processing time
    processing_time = (datetime.now() - start_time).total_seconds() * 1000
    
    # Log prediction to tracker
    performance_tracker.log_prediction(
        text=text,
        predicted_label=str(category),
        confidence=float(confidence),
        processing_time_ms=float(processing_time)
    )
    
    return category, confidence, predicted_label, processing_time


@app.get("/", response_model=dict)
async def root():
    """Root endpoint"""
    return {
        "message": "E-Commerce Product Classifier API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
        "monitoring": "/monitoring/dashboard-data"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy" if model is not None else "unhealthy",
        model_loaded=model is not None,
        device=str(device) if device else "N/A",
        categories=len(label_mapping) if label_mapping is not None else 0
    )


@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Predict product category for a single text
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        category, confidence, label, processing_time = predict_text(request.text)
        
        return PredictionResponse(
            text=request.text,
            category=category,
            confidence=confidence,
            label=label,
            processing_time_ms=processing_time
        )
        
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/predict/batch", response_model=BatchPredictionResponse)
async def predict_batch(request: BatchPredictionRequest):
    """
    Predict categories for multiple texts
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        start_time = datetime.now()
        predictions = []
        
        for text in request.texts:
            category, confidence, label, proc_time = predict_text(text)
            predictions.append(
                PredictionResponse(
                    text=text,
                    category=category,
                    confidence=confidence,
                    label=label,
                    processing_time_ms=proc_time
                )
            )
        
        total_time = (datetime.now() - start_time).total_seconds() * 1000
        
        return BatchPredictionResponse(
            predictions=predictions,
            total_processing_time_ms=total_time
        )
        
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/categories", response_model=dict)
async def get_categories():
    """Get all available categories"""
    if label_mapping is None:
        raise HTTPException(status_code=503, detail="Label mapping not loaded")
    
    categories = label_mapping.to_dict('records')
    return {
        "categories": categories,
        "total": len(categories)
    }


@app.get("/model/info", response_model=dict)
async def model_info():
    """Get model information"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "model_name": "distilbert-base-uncased",
        "task": "sequence-classification",
        "num_labels": len(label_mapping) if label_mapping else 0,
        "max_length": MAX_LENGTH,
        "device": str(device),
        "parameters": sum(p.numel() for p in model.parameters()),
        "trainable_parameters": sum(p.numel() for p in model.parameters() if p.requires_grad)
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

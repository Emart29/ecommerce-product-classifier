from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional, Dict, Any
from pathlib import Path
import pandas as pd
from datetime import datetime
import json

from src.monitoring.drift_detector import DriftDetector
from src.monitoring.performance_tracker import PerformanceTracker
from src.monitoring.ab_testing import ABTester

router = APIRouter()

# Initialize components
drift_detector = DriftDetector()
performance_tracker = PerformanceTracker()
ab_tester = ABTester()

@router.get("/drift", response_model=Dict[str, Any])
async def get_drift_report():
    """Get the latest drift report info."""
    report_dir = Path("data/monitoring/drift_reports")
    reports = list(report_dir.glob("*.html"))
    if not reports:
        return {"status": "No reports found", "latest_report": None}
    
    latest_report = max(reports, key=lambda p: p.stat().st_mtime)
    return {
        "status": "Success",
        "latest_report": str(latest_report.name),
        "generated_at": datetime.fromtimestamp(latest_report.stat().st_mtime).isoformat(),
        "report_url": f"/monitoring/drift/report/{latest_report.name}"
    }

@router.get("/performance", response_model=Dict[str, Any])
async def get_performance_metrics(window: int = 100):
    """Get current performance metrics."""
    metrics = performance_tracker.get_recent_metrics(window=window)
    return metrics

@router.get("/predictions", response_model=List[Dict[str, Any]])
async def get_recent_predictions(limit: int = 100, offset: int = 0):
    """Get recent predictions from the database."""
    import sqlite3
    try:
        with sqlite3.connect(performance_tracker.db_path) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM predictions ORDER BY timestamp DESC LIMIT ? OFFSET ?",
                (limit, offset)
            )
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/log")
async def log_ground_truth(prediction_id: int, true_label: str):
    """Log ground truth for a past prediction."""
    import sqlite3
    try:
        with sqlite3.connect(performance_tracker.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE predictions SET true_label = ? WHERE id = ?",
                (true_label, prediction_id)
            )
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Prediction ID not found")
            conn.commit()
        return {"message": "Ground truth logged successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/ab-test/results")
async def get_ab_test_results():
    """Get latest A/B test results."""
    results_dir = Path("data/monitoring/ab_tests")
    reports = list(results_dir.glob("*.json"))
    if not reports:
        return {"status": "No A/B tests found", "latest_result": None}
    
    latest_report = max(reports, key=lambda p: p.stat().st_mtime)
    with open(latest_report, 'r') as f:
        data = json.load(f)
    return data

@router.get("/dashboard-data")
async def get_dashboard_data():
    """Combine all monitoring data for the frontend dashboard."""
    metrics = performance_tracker.get_recent_metrics(window=1000)
    time_series = performance_tracker.get_performance_over_time(days=7)
    drift = await get_drift_report()
    ab_test = await get_ab_test_results()
    
    return {
        "metrics": metrics,
        "time_series": time_series,
        "drift": drift,
        "ab_test": ab_test,
        "last_updated": datetime.now().isoformat()
    }

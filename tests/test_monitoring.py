import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import os
from src.monitoring.drift_detector import DriftDetector
from src.monitoring.performance_tracker import PerformanceTracker
from src.monitoring.ab_testing import ABTester

@pytest.fixture
def temp_db_path(tmp_path):
    return tmp_path / "test_predictions.db"

@pytest.fixture
def temp_report_dir(tmp_path):
    return tmp_path / "reports"

def test_performance_tracker_init(temp_db_path):
    tracker = PerformanceTracker(db_path=temp_db_path)
    assert temp_db_path.exists()

def test_log_and_get_metrics(temp_db_path):
    tracker = PerformanceTracker(db_path=temp_db_path)
    tracker.log_prediction("test text", "Electronics", 0.9, 100.0, true_label="Electronics")
    tracker.log_prediction("wrong text", "Books", 0.8, 50.0, true_label="Electronics")
    
    metrics = tracker.get_recent_metrics(window=10)
    assert metrics["count"] == 2
    assert metrics["accuracy"] == 0.5
    assert metrics["avg_confidence"] == pytest.approx(0.85)

def test_ab_tester_significance():
    tester = ABTester()
    # Case with clear significance
    results_a = [1] * 70 + [0] * 30 # 70% acc
    results_b = [1] * 90 + [0] * 10 # 90% acc
    
    sig_test = tester.calculate_statistical_significance(results_a, results_b)
    assert sig_test["is_significant"] == True
    assert sig_test["p_value"] < 0.05

def test_drift_detector_psi():
    detector = DriftDetector()
    ref = np.random.normal(0, 1, 1000)
    curr = np.random.normal(0.5, 1, 1000) # Shifted
    
    psi = detector.calculate_psi(ref, curr)
    assert psi > 0
    assert detector.alert_if_drift_detected(psi, threshold=0.01) == True

def test_performance_over_time(temp_db_path):
    tracker = PerformanceTracker(db_path=temp_db_path)
    tracker.log_prediction("text", "Cat1", 0.9, 10.0)
    
    history = tracker.get_performance_over_time(days=1)
    assert len(history) >= 1
    assert "date" in history[0]
    assert "daily_count" in history[0]

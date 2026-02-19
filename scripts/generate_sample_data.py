import pandas as pd
import numpy as np
from pathlib import Path
import sqlite3
from datetime import datetime, timedelta
import random
import sys
import os

# Add src to path
sys.path.append(str(Path(__file__).parent.parent))

from src.monitoring.performance_tracker import PerformanceTracker
from src.monitoring.drift_detector import DriftDetector

def generate_mock_data(num_samples: int = 500):
    """
    Generate mock predictions and log them to the database.
    """
    tracker = PerformanceTracker()
    
    # Load label mapping to get realistic categories
    try:
        label_mapping = pd.read_csv("data/processed/label_mapping.csv")
        categories = label_mapping['category'].tolist()
    except:
        categories = ["Electronics", "Books", "Fashion", "Home & Garden", "Sports"]
        
    texts = [
        "iPhone 15 Pro Max case blue",
        "Python for Data Science book",
        "Running shoes for men size 10",
        "Cotton t-shirt white Large",
        "Kitchen blender 1000W professional",
        "Yoga mat non-slip 6mm",
        "Wireless mouse ergonomic",
        "Noise cancelling headphones black",
        "Garden tools set 5 pieces",
        "Organic coffee beans 1kg"
    ]
    
    start_date = datetime.now() - timedelta(days=7)
    
    print(f"Generating {num_samples} mock predictions...")
    
    with sqlite3.connect(tracker.db_path) as conn:
        cursor = conn.cursor()
        
        for i in range(num_samples):
            # Random text
            text = random.choice(texts) + f" {random.randint(100, 999)}"
            
            # Simulated prediction
            pred_category = random.choice(categories)
            # 70% accuracy simulation
            if random.random() < 0.70:
                true_category = pred_category
            else:
                true_category = random.choice(categories)
                
            confidence = random.uniform(0.5, 0.99)
            latency = random.uniform(20.0, 150.0)
            
            # Random timestamp over the last 7 days
            days_ago = random.uniform(0, 7)
            timestamp = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.execute("""
                INSERT INTO predictions (timestamp, text, true_label, predicted_label, confidence, processing_time_ms)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (timestamp, text, true_category, pred_category, confidence, latency))
            
        conn.commit()
    
    print(f"✅ Successfully populated {tracker.db_path} with {num_samples} samples.")

def create_drift_scenario():
    """
    Generate a mock drift report by comparing two different distributions.
    """
    print("Generating mock drift report...")
    detector = DriftDetector()
    
    # Reference data (sampled from train.csv if exists)
    ref_df = detector.reference_df
    if ref_df.empty:
        # Create dummy if training data missing
        ref_df = pd.DataFrame({
            'text': ["sample text " + str(i) for i in range(100)],
            'label': [random.randint(0, 18) for _ in range(100)]
        })
    
    # Create "current" data with a shifted distribution
    # For example, more samples of a specific category or different text lengths
    current_df = ref_df.copy()
    current_df['text'] = current_df['text'].apply(lambda x: x + " [DRIFTED CONTENT]" * random.randint(1, 5))
    
    report_path = detector.detect_drift(current_df, report_name="mock_drift_report.html")
    print(f"✅ Drift report generated at: {report_path}")

if __name__ == "__main__":
    # Ensure directories exist
    Path("data/monitoring").mkdir(parents=True, exist_ok=True)
    
    generate_mock_data(500)
    create_drift_scenario()

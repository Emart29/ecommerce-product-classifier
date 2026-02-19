import sqlite3
import pandas as pd
import json
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Any, Optional
import logging
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

logger = logging.getLogger(__name__)

class PerformanceTracker:
    """
    Tracks model performance by logging predictions and calculating metrics.
    """
    
    def __init__(self, db_path: Path = Path("data/monitoring/predictions.db")):
        self.db_path = db_path
        # Ensure directory exists
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.init_database()

    def init_database(self):
        """Initialize SQLite database for tracking predictions."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS predictions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                        text TEXT,
                        true_label TEXT,
                        predicted_label TEXT,
                        confidence REAL,
                        processing_time_ms REAL
                    )
                """)
                conn.commit()
            logger.info(f"Database initialized at {self.db_path}")
        except Exception as e:
            logger.error(f"Failed to initialize database: {e}")

    def log_prediction(
        self, 
        text: str, 
        predicted_label: str, 
        confidence: float, 
        processing_time_ms: float,
        true_label: Optional[str] = None
    ):
        """Log a single prediction to the database."""
        try:
            with sqlite3.connect(self.db_path) as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO predictions (text, predicted_label, confidence, processing_time_ms, true_label)
                    VALUES (?, ?, ?, ?, ?)
                """, (text, predicted_label, confidence, processing_time_ms, true_label))
                conn.commit()
        except Exception as e:
            logger.error(f"Failed to log prediction: {e}")

    def get_recent_metrics(self, window: int = 100) -> Dict[str, Any]:
        """
        Calculate metrics for the last N predictions that have true_labels.
        """
        try:
            with sqlite3.connect(self.db_path) as conn:
                query = f"""
                    SELECT true_label, predicted_label, confidence, processing_time_ms 
                    FROM predictions 
                    WHERE true_label IS NOT NULL 
                    ORDER BY timestamp DESC 
                    LIMIT {window}
                """
                df = pd.read_sql_query(query, conn)
                
            if df.empty:
                return {"status": "No data available", "count": 0}
            
            y_true = df['true_label']
            y_pred = df['predicted_label']
            
            metrics = {
                "count": len(df),
                "accuracy": accuracy_score(y_true, y_pred),
                "f1_macro": f1_score(y_true, y_pred, average='macro'),
                "precision_macro": precision_score(y_true, y_pred, average='macro', zero_division=0),
                "recall_macro": recall_score(y_true, y_pred, average='macro', zero_division=0),
                "avg_confidence": df['confidence'].mean(),
                "avg_latency_ms": df['processing_time_ms'].mean()
            }
            return metrics
        except Exception as e:
            logger.error(f"Failed to calculate metrics: {e}")
            return {"error": str(e)}

    def get_performance_over_time(self, days: int = 7) -> List[Dict[str, Any]]:
        """Get time series data for metrics."""
        try:
            # Group by day and calculate metrics
            with sqlite3.connect(self.db_path) as conn:
                query = """
                    SELECT 
                        date(timestamp) as date,
                        COUNT(*) as daily_count,
                        AVG(confidence) as avg_confidence,
                        AVG(processing_time_ms) as avg_latency
                    FROM predictions
                    WHERE timestamp >= date('now', ?)
                    GROUP BY date(timestamp)
                    ORDER BY date
                """
                df = pd.read_sql_query(query, conn, params=(f"-{days} days",))
                
            return df.to_dict(orient='records')
        except Exception as e:
            logger.error(f"Failed to get performance over time: {e}")
            return []

    def export_metrics_json(self, output_path: Path = Path("data/monitoring/metrics_dashboard.json")):
        """Export current metrics to JSON for the dashboard."""
        try:
            metrics = {
                "summary": self.get_recent_metrics(window=1000),
                "time_series": self.get_performance_over_time(days=30),
                "last_updated": datetime.now().isoformat()
            }
            output_path.parent.mkdir(parents=True, exist_ok=True)
            with open(output_path, 'w') as f:
                json.dump(metrics, f, indent=4)
            logger.info(f"Metrics exported to {output_path}")
        except Exception as e:
            logger.error(f"Failed to export metrics: {e}")

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    tracker = PerformanceTracker()
    print("Performance Tracker initialized.")

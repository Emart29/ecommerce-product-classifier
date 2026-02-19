import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, Optional, Tuple
import logging
from datetime import datetime
from evidently import Report
from evidently.presets import DataDriftPreset, ClassificationPreset
from evidently import metrics

# Setup logger
logger = logging.getLogger(__name__)

class DriftDetector:
    """
    Detects data and prediction drift using Evidently AI.
    """
    
    def __init__(
        self,
        reference_data_path: Path = Path("data/processed/train.csv"),
        report_dir: Path = Path("data/monitoring/drift_reports"),
        sample_size: int = 1000
    ):
        self.reference_data_path = reference_data_path
        self.report_dir = report_dir
        self.sample_size = sample_size
        
        # Ensure report directory exists
        self.report_dir.mkdir(parents=True, exist_ok=True)
        
        self.reference_df = self.load_reference_data()

    def load_reference_data(self) -> pd.DataFrame:
        """
        Load sample from training set to use as reference.
        
        Returns:
            Sampled reference DataFrame
        """
        try:
            if not self.reference_data_path.exists():
                logger.warning(f"Reference data not found at {self.reference_data_path}. Creating empty DataFrame.")
                return pd.DataFrame(columns=['text', 'label'])
            
            df = pd.read_csv(self.reference_data_path)
            # Ensure we have the required columns
            # In our case, the training data usually has 'text' and 'label' (or 'category')
            # Let's check headers if possible, but assuming standard names
            sample = df.sample(min(len(df), self.sample_size), random_state=42)
            logger.info(f"Loaded {len(sample)} reference samples")
            return sample
        except Exception as e:
            logger.error(f"Error loading reference data: {e}")
            return pd.DataFrame()

    def detect_drift(
        self, 
        current_df: pd.DataFrame, 
        report_name: Optional[str] = None
    ) -> str:
        """
        Run drift analysis comparing reference data vs current production data.
        
        Args:
            current_df: Current data from production
            report_name: Optional custom name for the report
            
        Returns:
            Path to the generated HTML report
        """
        if self.reference_df.empty or current_df.empty:
            logger.error("Reference or current data is empty. Cannot detect drift.")
            return ""

        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_file = report_name or f"drift_report_{timestamp}.html"
            report_path = self.report_dir / report_file
            
            # Initialize Evidently report
            drift_report = Report(metrics=[
                DataDriftPreset(),
                ClassificationPreset(),
            ])
            
            # Rename columns if necessary to match reference
            # Assuming current_df has 'text' and 'predicted_category'
            # We might want to compare 'text' for data drift
            
            drift_report.run(reference_data=self.reference_df, current_data=current_df)
            drift_report.save_html(str(report_path))
            
            logger.info(f"Drift report generated at {report_path}")
            return str(report_path)
            
        except Exception as e:
            logger.error(f"Drift detection failed: {e}")
            return ""

    @staticmethod
    def calculate_psi(reference: np.ndarray, current: np.ndarray, buckets: int = 10) -> float:
        """
        Calculate Population Stability Index (PSI).
        
        Args:
            reference: Reference distribution
            current: Current distribution
            buckets: Number of buckets
            
        Returns:
            PSI value
        """
        def get_probs(arr, bins):
            counts, _ = np.histogram(arr, bins=bins)
            return counts / len(arr)

        try:
            # Create buckets based on reference
            min_val = min(min(reference), min(current))
            max_val = max(max(reference), max(current))
            bins = np.linspace(min_val, max_val, buckets + 1)
            
            expected_probs = get_probs(reference, bins)
            actual_probs = get_probs(current, bins)
            
            # Avoid division by zero
            expected_probs = np.where(expected_probs == 0, 0.0001, expected_probs)
            actual_probs = np.where(actual_probs == 0, 0.0001, actual_probs)
            
            psi_value = np.sum((actual_probs - expected_probs) * np.log(actual_probs / expected_probs))
            return float(psi_value)
        except Exception as e:
            logger.error(f"PSI calculation failed: {e}")
            return 0.0

    def alert_if_drift_detected(self, psi_value: float, threshold: float = 0.1) -> bool:
        """
        Check if drift exceeds threshold and log alert.
        
        Args:
            psi_value: Calculated PSI
            threshold: Drift threshold (default 0.1 for minor drift, 0.2 for major)
            
        Returns:
            True if drift detected
        """
        if psi_value > threshold:
            logger.warning(f"⚠️ DRIFT DETECTED! PSI: {psi_value:.4f} (Threshold: {threshold})")
            return True
        return False

if __name__ == "__main__":
    # Test setup
    logging.basicConfig(level=logging.INFO)
    detector = DriftDetector()
    print("Drift Detector initialized.")

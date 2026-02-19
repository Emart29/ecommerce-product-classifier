import numpy as np
import pandas as pd
from scipy import stats
from pathlib import Path
from typing import Dict, Any, List, Optional
import logging
from datetime import datetime
import json

logger = logging.getLogger(__name__)

class ABTester:
    """
    Simulates and analyzes A/B tests between different model versions.
    """
    
    def __init__(self, results_dir: Path = Path("data/monitoring/ab_tests")):
        self.results_dir = results_dir
        self.results_dir.mkdir(parents=True, exist_ok=True)

    def split_traffic(self, traffic_ratio: float = 0.5) -> str:
        """
        Determine which model to use based on traffic ratio.
        
        Args:
            traffic_ratio: Probability of routing to Model B
            
        Returns:
            "model_a" or "model_b"
        """
        return "model_b" if np.random.random() < traffic_ratio else "model_a"

    def calculate_statistical_significance(
        self, 
        results_a: List[int], 
        results_b: List[int]
    ) -> Dict[str, Any]:
        """
        Calculate if the difference between A and B is statistically significant.
        Using Chi-square test for accuracy (proportions).
        
        Args:
            results_a: List of outcomes (1 for correct, 0 for incorrect) for Model A
            results_b: List of outcomes (1 for correct, 0 for incorrect) for Model B
            
        Returns:
            Dictionary with p-value and significance flag
        """
        success_a = sum(results_a)
        total_a = len(results_a)
        success_b = sum(results_b)
        total_b = len(results_b)
        
        # Contingency table
        # [[success_a, total_a - success_a], [success_b, total_b - success_b]]
        table = np.array([
            [success_a, total_a - success_a],
            [success_b, total_b - success_b]
        ])
        
        try:
            chi2, p_value, _, _ = stats.chi2_contingency(table)
            
            # T-test for latency or confidence
            # (Just as an example, though not passed in here)
            
            return {
                "p_value": float(p_value),
                "is_significant": p_value < 0.05,
                "improvement": (success_b/total_b) - (success_a/total_a) if total_a > 0 and total_b > 0 else 0
            }
        except Exception as e:
            logger.error(f"Stat test failed: {e}")
            return {"error": str(e)}

    def generate_comparison_report(
        self,
        metrics_a: Dict[str, Any],
        metrics_b: Dict[str, Any],
        sig_test: Dict[str, Any]
    ) -> str:
        """
        Generate and save a comparison report between two models.
        """
        report = {
            "timestamp": datetime.now().isoformat(),
            "model_a": metrics_a,
            "model_b": metrics_b,
            "statistical_significance": sig_test,
            "winner": "model_b" if sig_test.get("is_significant") and sig_test.get("improvement", 0) > 0 else "model_a"
        }
        
        report_path = self.results_dir / f"ab_test_{datetime.now().strftime('%Y%md_%H%M%S')}.json"
        with open(report_path, 'w') as f:
            json.dump(report, f, indent=4)
            
        logger.info(f"A/B test report saved to {report_path}")
        return str(report_path)

    def run_ab_test_simulation(
        self, 
        model_a_acc: float = 0.68, 
        model_b_acc: float = 0.72, 
        num_samples: int = 1000
    ):
        """Mock running an A/B test for demonstration."""
        results_a = np.random.choice([1, 0], size=num_samples, p=[model_a_acc, 1-model_a_acc]).tolist()
        results_b = np.random.choice([1, 0], size=num_samples, p=[model_b_acc, 1-model_b_acc]).tolist()
        
        metrics_a = {"accuracy": sum(results_a)/num_samples, "samples": num_samples}
        metrics_b = {"accuracy": sum(results_b)/num_samples, "samples": num_samples}
        
        sig_test = self.calculate_statistical_significance(results_a, results_b)
        self.generate_comparison_report(metrics_a, metrics_b, sig_test)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    tester = ABTester()
    tester.run_ab_test_simulation()
    print("A/B Tester simulation completed.")

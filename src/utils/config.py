"""
Lightweight config helper.
"""
from typing import Dict
import os


def load_config() -> Dict[str, str]:
    """Load a minimal config from environment variables with sane defaults."""
    return {
        "MODEL_PATH": os.environ.get("MODEL_PATH", "models/distilbert-v1"),
        "LABEL_MAPPING_PATH": os.environ.get("LABEL_MAPPING_PATH", "data/processed/label_mapping.csv"),
    }

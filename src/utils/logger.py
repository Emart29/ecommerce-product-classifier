"""
Simple logger helper for the project.
"""
import logging
from typing import Optional


def get_logger(name: Optional[str] = None) -> logging.Logger:
    logger_name = name or __name__
    logger = logging.getLogger(logger_name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger

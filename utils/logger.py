"""
Logging Utility Module

Configures file handlers for info logs, error logs, and stdout streaming.
"""

import logging
import os

# Create logs directory if needed
os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("AI-Surveillance")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers if re-imported
if not logger.handlers:
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    # General Log File Handler
    info_handler = logging.FileHandler("logs/surveillance.log")
    info_handler.setLevel(logging.INFO)
    info_handler.setFormatter(formatter)

    # Error Log File Handler
    error_handler = logging.FileHandler("logs/errors.log")
    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # Console Output Handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(info_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)
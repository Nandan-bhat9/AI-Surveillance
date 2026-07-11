import logging
import os

# Create logs directory
os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("AI-Surveillance")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers
if not logger.handlers:

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    # ----------------------------
    # General Log File
    # ----------------------------
    info_handler = logging.FileHandler(
        "logs/surveillance.log"
    )

    info_handler.setLevel(logging.INFO)
    info_handler.setFormatter(formatter)

    # ----------------------------
    # Error Log File
    # ----------------------------
    error_handler = logging.FileHandler(
        "logs/errors.log"
    )

    error_handler.setLevel(logging.ERROR)
    error_handler.setFormatter(formatter)

    # ----------------------------
    # Console Output
    # ----------------------------
    console_handler = logging.StreamHandler()

    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(info_handler)
    logger.addHandler(error_handler)
    logger.addHandler(console_handler)
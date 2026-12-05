import logging  # Standard Python logging
import sys

logging.basicConfig(
    level=logging.INFO,  # Capture INFO, WARNING, ERROR and CRITICAL
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)  # Return a named logger

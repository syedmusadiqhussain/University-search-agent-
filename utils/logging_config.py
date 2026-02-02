# -*- coding: utf-8 -*-
"""
Logging Configuration — Day 5
Setup structured logging with error monitoring
"""

import logging
import sys
from datetime import datetime
from pathlib import Path


def setup_logging(log_level: str = "INFO", log_file: str = None):
    """
    Configure application logging.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Optional path to log file. If None, logs only to console.
    """
    # Create logs directory if it doesn't exist
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Configure logging format
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    
    # Root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    # Remove existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)
    root_logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(log_format)
        root_logger.addHandler(file_handler)
    
    # Error handler (separate file for errors)
    if log_file:
        error_log_path = Path(log_file).parent / "errors.log"
        error_handler = logging.FileHandler(error_log_path, encoding='utf-8')
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(log_format)
        root_logger.addHandler(error_handler)
    
    return root_logger


def log_search_event(logger: logging.Logger, event_type: str, details: dict):
    """
    Log a search-related event with structured details.
    
    Args:
        logger: Logger instance
        event_type: Type of event (search_started, search_completed, search_error)
        details: Dictionary with event details
    """
    log_entry = {
        "event_type": event_type,
        "timestamp": datetime.utcnow().isoformat(),
        **details
    }
    logger.info(f"SEARCH_EVENT: {log_entry}")


def log_error_with_context(logger: logging.Logger, error: Exception, context: dict = None):
    """
    Log an error with additional context.
    
    Args:
        logger: Logger instance
        error: Exception that occurred
        context: Additional context dictionary
    """
    error_details = {
        "error_type": type(error).__name__,
        "error_message": str(error),
        "timestamp": datetime.utcnow().isoformat()
    }
    
    if context:
        error_details["context"] = context
    
    logger.error(f"ERROR: {error_details}", exc_info=True)

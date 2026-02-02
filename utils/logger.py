# -*- coding: utf-8 -*-
"""
Advanced Logging Configuration with Colors
Day 4-5: Production Polish
"""

import logging
import sys
from datetime import datetime
from pathlib import Path

# Try to import colorama, fallback if missing
try:
    from colorama import init, Fore, Style
    init(autoreset=True)
    HAS_COLOR = True
except ImportError:
    HAS_COLOR = False

def setup_logger(name="UniversitySearchAgent", log_file="logs/app.log", level="INFO"):
    """
    Configure a colored logger for console and file output.
    
    Args:
        name: Logger name
        log_file: Path to log file
        level: Logging level string
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, level.upper()))
    logger.handlers.clear()  # Remove existing handlers

    # Create logs directory
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)

    # --- FORMATTERS ---
    file_fmt = logging.Formatter(
        '%(asctime)s - %(name)s - [%(levelname)s] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    if HAS_COLOR:
        # Custom colored formatter
        class ColoredFormatter(logging.Formatter):
            COLORS = {
                logging.DEBUG: Fore.CYAN,
                logging.INFO: Fore.GREEN,
                logging.WARNING: Fore.YELLOW,
                logging.ERROR: Fore.RED,
                logging.CRITICAL: Fore.RED + Style.BRIGHT,
            }

            def format(self, record):
                color = self.COLORS.get(record.levelno, "")
                reset = Style.RESET_ALL
                # We color the [LEVEL] part
                timestamp = self.formatTime(record, self.datefmt)
                level_name = f"[{record.levelname}]"
                message = record.getMessage()
                
                return f"{color}{level_name}{reset} {message}"

        console_fmt = ColoredFormatter(datefmt='%H:%M:%S')
    else:
        console_fmt = logging.Formatter('[%(levelname)s] %(message)s')

    # --- HANDLERS ---
    
    # Console Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(getattr(logging, level.upper()))
    console_handler.setFormatter(console_fmt)
    logger.addHandler(console_handler)

    # File Handler
    if log_file:
        file_handler = logging.FileHandler(log_file, encoding='utf-8')
        file_handler.setLevel(logging.DEBUG)  # Always log everything to file
        file_handler.setFormatter(file_fmt)
        logger.addHandler(file_handler)

    return logger

# Global logger instance
logger = setup_logger()

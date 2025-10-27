import sys
import logging
from typing import Optional


def setup_logging(
    level: str = "INFO",
    format_string: Optional[str] = None,
    log_file: Optional[str] = None,
    console_output: bool = True
) -> logging.Logger:
    """Setup logging configuration for the library.
    
    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL).
        format_string: Custom log format string.
        log_file: Path to log file (optional).
        console_output: Whether to output logs to console.
    
    Returns:
        Configured logger instance.
    """
    if format_string is None:
        format_string = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    
    # Create logger for library
    logger = logging.getLogger("xback")
    logger.setLevel(getattr(logging, level.upper()))
    
    # Clear existing handlers
    logger.handlers.clear()
    
    # Create formatter with custom time format
    formatter = logging.Formatter(format_string, datefmt='%Y-%m-%d %H:%M:%S')
    
    # Console output
    if console_output:
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    
    # File output
    if log_file:
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    # Enable propagation for child loggers
    logger.propagate = False
    
    return logger


def get_logger(name: str) -> logging.Logger:
    """Get logger for specific module.
    
    Args:
        name: Module name (e.g., 'agent.openai' or 'trading.trader').
    
    Returns:
        Logger instance for the module.
    """
    logger = logging.getLogger(f"xback.{name}")
    
    # If parent logger is not configured, setup basic logging
    parent_logger = logging.getLogger("xback")
    if not parent_logger.handlers:
        setup_logging()
    
    return logger


# Predefined configurations
def setup_development_logging() -> logging.Logger:
    """Setup logging for development."""
    return setup_logging(
        level="DEBUG",
        format_string="%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s",
        console_output=True
    )

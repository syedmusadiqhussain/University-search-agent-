"""
Error Handler Utilities
Decorator for handling API errors consistently
"""

from functools import wraps
from typing import Callable, Any
import logging

logger = logging.getLogger(__name__)


def handle_api_errors(func: Callable) -> Callable:
    """
    Decorator to handle API errors consistently.
    
    Catches exceptions and logs them appropriately, then re-raises
    with user-friendly error messages.
    
    Args:
        func: The function to wrap
        
    Returns:
        Wrapped function with error handling
    """
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            logger.error(f"ValueError in {func.__name__}: {str(e)}")
            raise ValueError(f"Invalid input: {str(e)}")
        except KeyError as e:
            logger.error(f"KeyError in {func.__name__}: {str(e)}")
            raise ValueError(f"Missing required key: {str(e)}")
        except ConnectionError as e:
            logger.error(f"ConnectionError in {func.__name__}: {str(e)}")
            raise ConnectionError(f"Connection failed: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error in {func.__name__}: {str(e)}", exc_info=True)
            raise Exception(f"An error occurred in {func.__name__}: {str(e)}")
    
    return wrapper

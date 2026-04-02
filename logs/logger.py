import logging
from pathlib import Path


def get_logger(name: str) -> logging.Logger:
    """
    Create and configure a reusable logger instance with both console and file handlers.

    This function provides a standardized logging configuration for the entire application.
    It ensures that logs are emitted to:
        1. Console (stdout) for real-time visibility
        2. File (`logs/app.log`) for persistence and debugging

    The logger is configured only once per unique logger name to prevent duplicate
    log entries caused by multiple handler attachments.

    Parameters
    ----------
    name : str
        The name of the logger, typically passed as `__name__` from the calling module.
        This helps identify the source of log messages across different modules.

    Returns
    -------
    logging.Logger
        A configured logger instance with:
            - INFO level logging (default)
            - StreamHandler (console output)
            - FileHandler (persistent log storage)
            - Standardized log formatting

    Logging Configuration
    ---------------------
    Log Level:
        INFO (can be adjusted to DEBUG/ERROR as needed)

    Format:
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"

        Example:
        2026-04-02 15:10:01 | INFO | loaders.pdf_loader | PDF loaded successfully

    Handlers:
        1. StreamHandler:
            - Outputs logs to console
            - Useful for development and real-time monitoring

        2. FileHandler:
            - Writes logs to: logs/app.log
            - Automatically creates the `logs/` directory if it does not exist
            - Useful for debugging, auditing, and production tracing

    File Location
    -------------
    Logs are stored at:
        ./logs/app.log

    The path is relative to the application's working directory.

    Behavior
    --------
    - Prevents duplicate handlers using:
        `if not logger.handlers`
    - Ensures idempotent logger creation
    - Multiple modules can safely call this function without duplicating logs

    Raises
    ------
    OSError
        If the log directory cannot be created due to permission issues.
    IOError
        If the log file cannot be written.

    Notes
    -----
    - This is a centralized logging utility intended to enforce consistency.
    - All modules in the project should import and use this function instead of
      creating independent logger configurations.
    - Logging level can be externalized via environment variables for flexibility.

    Limitations
    -----------
    - Uses a single log file (`app.log`) for all modules
    - Does not implement log rotation (can be added via RotatingFileHandler)
    - Not asynchronous (may block in high-throughput systems)

    Future Improvements
    -------------------
    - Add RotatingFileHandler or TimedRotatingFileHandler for log rotation
    - Support JSON structured logging for observability platforms (ELK, Datadog)
    - Add correlation IDs for distributed tracing
    - Make log level configurable via environment variables

    Example
    -------
    >>> from utils.logger import get_logger
    >>> logger = get_logger(__name__)
    >>> logger.info("Application started")

    >>> try:
    ...     1 / 0
    ... except Exception:
    ...     logger.exception("An error occurred")

    Best Practices
    --------------
    - Use:
        logger.info()     → normal operations
        logger.debug()    → detailed internal state
        logger.warning()  → recoverable issues
        logger.error()    → known failures
        logger.exception()→ unexpected exceptions (includes traceback)

    - Avoid logging sensitive information (tokens, passwords, PII)
    - Keep log messages structured and meaningful
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        # File handler
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)

        log_file = log_dir / f"{name}.log"
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)

        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    return logger
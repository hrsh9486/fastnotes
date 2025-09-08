import logging
from enum import StrEnum


LOG_FORMAT_DEBUG = "%(levelname)s:%(pathname):%(funcname):%(lineno)d"

class LogLevels(StrEnum):
    info = "INFO"
    warn = "WARN"
    error = "ERROR"
    debug = "DEBUG"


def configure_logging(log_level: str = LogLevels.error):
    # Formatting input
    log_level = str(log_level).upper()
    log_levels = [level.value for level in LogLevels]


    # Default to error if level malformed
    if log_level not in log_levels:
        logging.basicConfig(level = LogLevels.error)
        return
    
    if log_level == LogLevels.debug:
        logging.basicConfig(level = LogLevels.debug)
        return
    
    logging.basicConfig(level = log_level)
     
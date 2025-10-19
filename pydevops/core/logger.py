import logging
from logging.handlers import RotatingFileHandler
import json

class JsonFormatter(logging.Formatter):
    """Formatter pour logger en format JSON."""
    def format(self, record):
        log_record = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "message": record.getMessage(),
            "module": record.name,
        }
        return json.dumps(log_record)

def setup_logger(name: str, log_file: str, level: str = 'INFO'):
    """
    Configure et retourne un logger.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level.upper())

    logger.propagate = False
    
    if logger.hasHandlers():
        return logger

    handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=5)
    
    formatter = JsonFormatter()
    handler.setFormatter(formatter)
    
    logger.addHandler(handler)
    
    return logger
log = setup_logger('default_logger', 'default.log', 'DEBUG')

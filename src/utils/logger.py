from loguru import logger
import sys
import os

def setup_logger():
    logger.remove()

    logger.add(
        sys.stdout,
        format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{module}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
        level= "INFO"
    )

    os.makedirs('logs',exist_ok=True)
    logger.add(
        "logs/sage_{time:YYYY-MM-DD}.log",
        rotation="10 MB",
        retention= "7 days",
        level= "DEBUG"
    )

    logger.info("Logger initialized")
    return logger

logger = setup_logger()
from loguru import logger
import sys

logger.remove()

logger.add(
    sys.stdout,
    format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{message}</cyan>",
    colorize=True,
    level="DEBUG"
)

logger.add(
    "notifications.log",
    format="{time:YYYY-MM-DD HH:mm:ss} [{level}] {message}",
    level="DEBUG",
    encoding="utf-8",
    rotation="10 MB",
    retention="7 days"
)

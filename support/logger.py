import logging

logger = logging.getLogger("ui-tests")
logger.setLevel(logging.DEBUG)

if not logger.handlers:
    handler = logging.FileHandler("test_automation.log")
    handler.setLevel(logging.DEBUG)
    formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

import logging
import sys

from config.settings import LOG_LEVEL


def get_logger(name: str):

    logger = logging.getLogger(name)

    if not logger.handlers:

        logger.setLevel(LOG_LEVEL)

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        console_handler = logging.StreamHandler(sys.stdout)

        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

    return logger
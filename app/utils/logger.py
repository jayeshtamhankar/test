import logging
from logging.handlers import RotatingFileHandler
import os

from app.utils.socketio_log_handler import SocketIOLogHandler
from app.utils.datetime_utils import fmt_filename_ts

LOG_DIR = "logs"


def setup_logger(name="backend"):
    os.makedirs(LOG_DIR, exist_ok=True)
    session_ts = fmt_filename_ts()

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # 🔑 remove old handlers (important)
    if logger.handlers:
        for h in list(logger.handlers):
            logger.removeHandler(h)
            h.close()

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(threadName)s | %(name)s | %(message)s"
    )

    log_file = os.path.join(LOG_DIR, f"backend_{session_ts}.log")

    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=5 * 1024 * 1024,
        backupCount=5
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)

    socketio_handler = SocketIOLogHandler()
    socketio_handler.setFormatter(formatter)
    socketio_handler.setLevel(logging.INFO)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
    logger.addHandler(socketio_handler)

    logger.info(f"Logging started (session={session_ts})")
    return logger

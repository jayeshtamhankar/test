import logging
from app.extensions.socketio import socketio

class SocketIOLogHandler(logging.Handler):
    def emit(self, record):
            try:
                if record.levelno < logging.INFO:
                    return

                socketio.emit("log_event", {
                    "level": record.levelname,
                    "message": record.getMessage(),
                    "time": record.created,
                    "logger": record.name,
                    "thread": record.threadName
                })
            except Exception:
                pass

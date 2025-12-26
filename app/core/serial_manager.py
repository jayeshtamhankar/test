import serial
import threading
import time
import json
from queue import Queue, Empty

class SerialManager:
    def __init__(self, port, baud, timeout=1):
        self.port = port
        self.baud = baud
        self.timeout = timeout

        self.ser = None
        self.running = False
        self.thread = None

        self.queue = Queue(maxsize=1000)

    def connect(self):
        try:
            self.ser = serial.Serial(self.port, self.baud, timeout=self.timeout)
            print(f"[SERIAL] Connected to {self.port}")
            return True
        except serial.SerialException as e:
            print(f"[SERIAL] Connection failed: {e}")
            return False

    def start(self):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False
        if self.ser and self.ser.is_open:
            self.ser.close()

    def _run(self):
        while self.running:
            if not self.ser or not self.ser.is_open:
                self.connect()
                time.sleep(2)
                continue

            try:
                line = self.ser.readline().decode("utf-8", errors="ignore").strip()
                if line:
                    self.queue.put_nowait(json.loads(line))
            except Exception:
                if self.ser:
                    self.ser.close()

    def get_data(self):
        try:
            return self.queue.get_nowait()
        except Empty:
            return None

    def status(self):
        return {
            "connected": bool(self.ser and self.ser.is_open),
            "port": self.port,
            "baud": self.baud,
            "queue_size": self.queue.qsize()
        }

    def reconfigure(self, port=None, baud=None):
        self.stop()
        if port:
            self.port = port
        if baud:
            self.baud = baud
        self.start()

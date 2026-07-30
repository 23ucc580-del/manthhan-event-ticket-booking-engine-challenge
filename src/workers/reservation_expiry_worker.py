import threading
import time


class ReservationExpiryWorker:
    def __init__(self, reservation_service, interval_seconds=5):
        self.reservation_service = reservation_service
        self.interval_seconds = interval_seconds
        self._thread = None
        self._stop = threading.Event()

    def start(self):
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join()

    def _run(self):
        while not self._stop.is_set():
            self.reservation_service.expire_reservations()
            time.sleep(self.interval_seconds)

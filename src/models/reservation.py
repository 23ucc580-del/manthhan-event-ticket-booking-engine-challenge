import time
from enum import Enum

from .ids import next_id


class ReservationStatus(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    CANCELLED = "CANCELLED"


class Reservation:
    def __init__(self, seat_id: str, event_id: str, user_id: str, ttl_seconds: float = 300):
        self.id = next_id("res")
        self.seat_id = seat_id
        self.event_id = event_id
        self.user_id = user_id
        self.status = ReservationStatus.ACTIVE
        self.created_at = time.time()
        self.expires_at = self.created_at + ttl_seconds

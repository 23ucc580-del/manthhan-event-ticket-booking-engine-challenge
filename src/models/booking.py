import time
from enum import Enum

from .ids import next_id


class BookingStatus(str, Enum):
    PENDING = "PENDING"
    CONFIRMED = "CONFIRMED"
    CANCELLED = "CANCELLED"


class Booking:
    def __init__(self, reservation_id: str, seat_id: str, event_id: str, user_id: str, amount: float):
        self.id = next_id("bkg")
        self.reservation_id = reservation_id
        self.seat_id = seat_id
        self.event_id = event_id
        self.user_id = user_id
        self.amount = amount
        self.status = BookingStatus.PENDING
        self.refunded = False
        self.created_at = time.time()

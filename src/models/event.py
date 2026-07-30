import time
from enum import Enum

from .ids import next_id


class EventStatus(str, Enum):
    DRAFT = "DRAFT"
    PUBLISHED = "PUBLISHED"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class Event:
    def __init__(self, name: str, total_seats: int, price: float):
        self.id = next_id("evt")
        self.name = name
        self.total_seats = total_seats
        self.price = price
        self.status = EventStatus.DRAFT
        self.seat_ids: list[str] = []
        self.created_at = time.time()

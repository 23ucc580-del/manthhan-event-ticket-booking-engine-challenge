from enum import Enum


class SeatStatus(str, Enum):
    AVAILABLE = "AVAILABLE"
    RESERVED = "RESERVED"
    BOOKED = "BOOKED"


class Seat:
    def __init__(self, id: str, event_id: str, seat_number: int, price: float):
        self.id = id
        self.event_id = event_id
        self.seat_number = seat_number
        self.price = price
        self.status = SeatStatus.AVAILABLE

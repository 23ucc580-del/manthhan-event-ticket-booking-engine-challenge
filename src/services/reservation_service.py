import time

from ..models.event import EventStatus
from ..exceptions import NotFoundError, InvalidStateError
from ..models.reservation import Reservation, ReservationStatus
from ..models.seat import SeatStatus


class ReservationService:
    def __init__(self, store, event_service):
        self.store = store
        self.event_service = event_service

    def reserve_seat(self, event_id, seat_id, user_id, ttl_seconds=300):
        seat = self.store.get_seat(seat_id)
        if not seat:
            raise NotFoundError("seat not found")
        if seat.status == SeatStatus.RESERVED or seat.status == SeatStatus.BOOKED:
            raise InvalidStateError("seat already reserved")
        event = self.event_service.get_event(event_id)
        if not event:
            raise NotFoundError("event not found")
        if event.status != EventStatus.PUBLISHED:
            raise InvalidStateError("event not published")
        reservation = Reservation(seat_id, event_id, user_id, ttl_seconds)
        seat.status = SeatStatus.RESERVED
        self.store.add_reservation(reservation)
        return reservation

    def cancel_reservation(self, reservation_id):
        reservation = self.store.get_reservation(reservation_id)
        if not reservation:
            raise NotFoundError("reservation not found")
        if reservation.status != ReservationStatus.ACTIVE:
            raise InvalidStateError("reservation already active")
        reservation.status = ReservationStatus.CANCELLED
        seat = self.store.get_seat(reservation.seat_id)
        seat.status = SeatStatus.AVAILABLE
        self.store.add_seat(seat)

        return reservation

    def expire_reservations(self):
        now = time.time()
        expired = []
        for reservation in self.store.reservations.values():
            if reservation.status == ReservationStatus.ACTIVE and now > reservation.expires_at:
                reservation.status = ReservationStatus.EXPIRED
                expired.append(reservation)
        return expired

    def get_reservation(self, reservation_id):
        reservation = self.store.get_reservation(reservation_id)
        if not reservation:
            raise NotFoundError("reservation not found")

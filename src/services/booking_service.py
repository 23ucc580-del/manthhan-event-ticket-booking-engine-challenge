from ..exceptions import NotFoundError, InvalidStateError, PaymentError, ValidationError
from ..models.booking import Booking, BookingStatus
from ..models.seat import SeatStatus


class BookingService:
    def __init__(self, store, payment_service):
        self.store = store
        self.payment_service = payment_service

    def create_booking(self, reservation_id, user_id):
        reservation = self.store.get_reservation(reservation_id)
        if not reservation:
            raise NotFoundError("reservation not found")
        if reservation.status != "ACTIVE":
            raise InvalidStateError("reservation not active")
        if reservation.user_id != user_id:
            raise ValidationError("incorrect user")
        seat = self.store.get_seat(reservation.seat_id)
        booking = Booking(reservation.id, seat.id, reservation.event_id, user_id, seat.price)
        self.store.add_booking(booking)
        seat.status = SeatStatus.BOOKED
        self.payment_service.process_payment(booking.id, booking.amount)
        return booking

    def cancel_booking(self, booking_id):
        if not booking_id:
            raise NotFoundError("booking not found")
        booking = self.store.get_booking(booking_id)
        if booking.status != BookingStatus.CONFIRMED:
            raise InvalidStateError("booking not confirmed")
        booking.status = BookingStatus.CANCELLED
        seat = self.store.get_seat(booking.seat_id)
        seat.status = SeatStatus.AVAILABLE
        self.store.add_seat(seat)
        return booking

    def get_booking(self, booking_id):
        booking = self.store.get_booking(booking_id)
        if not booking:
            raise NotFoundError("booking not found")

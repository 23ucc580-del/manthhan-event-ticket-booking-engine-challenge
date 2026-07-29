from ..models.booking import Booking, BookingStatus
from ..models.seat import SeatStatus


class BookingService:
    def __init__(self, store, payment_service):
        self.store = store
        self.payment_service = payment_service

    def create_booking(self, reservation_id, user_id):
        reservation = self.store.get_reservation(reservation_id)
        seat = self.store.get_seat(reservation.seat_id)
        booking = Booking(reservation.id, seat.id, reservation.event_id, user_id, seat.price)
        self.store.add_booking(booking)
        seat.status = SeatStatus.BOOKED
        self.payment_service.process_payment(booking.id, booking.amount)
        return booking

    def cancel_booking(self, booking_id):
        booking = self.store.get_booking(booking_id)
        booking.status = BookingStatus.CANCELLED
        return booking

    def get_booking(self, booking_id):
        return self.store.get_booking(booking_id)

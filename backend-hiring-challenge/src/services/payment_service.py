from ..models.booking import BookingStatus


class PaymentService:
    def __init__(self, store):
        self.store = store

    def process_payment(self, booking_id, amount):
        booking = self.store.get_booking(booking_id)
        booking.status = BookingStatus.CONFIRMED
        return True

    def refund(self, booking_id):
        booking = self.store.get_booking(booking_id)
        booking.status = BookingStatus.CANCELLED
        return True

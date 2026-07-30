from ..exceptions import PaymentError
from ..models.booking import BookingStatus


class PaymentService:
    def __init__(self, store):
        self.store = store

    def process_payment(self, booking_id, amount, method=None):
        booking = self.store.get_booking(booking_id)
        if method is not None:
            result = method.pay(amount)
            if not result.success:
                raise PaymentError(result.message or "payment failed")
        booking.status = BookingStatus.CONFIRMED
        return True

    def refund(self, booking_id):
        booking = self.store.get_booking(booking_id)
        booking.status = BookingStatus.CANCELLED
        return True

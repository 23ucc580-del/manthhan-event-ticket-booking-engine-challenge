from ..exceptions import InvalidStateError
from ..exceptions import PaymentError, NotFoundError
from ..models.booking import BookingStatus


class PaymentService:
    def __init__(self, store):
        self.store = store

    def process_payment(self, booking_id, amount, method=None):
        booking = self.store.get_booking(booking_id)
        if not booking:
            raise NotFoundError("invalid booking id")
        if booking.amount != amount:
            raise PaymentError("invalid amount")
        if method is not None:
            result = method.pay(amount)
            if not result.success:
                raise PaymentError(result.message or "payment failed")
        booking.status = BookingStatus.CONFIRMED
        return True

    def refund(self, booking_id):
        booking = self.store.get_booking(booking_id)
        if not booking:
            raise NotFoundError("invalid booking id")
        if booking.status != BookingStatus.CONFIRMED:
            raise InvalidStateError("invalid booking status")
        booking.status = BookingStatus.CANCELLED
        booking.refunded = True
        return True

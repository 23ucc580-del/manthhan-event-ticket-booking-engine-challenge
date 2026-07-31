from ..exceptions import ValidationError, InvalidStateError, NotFoundError
from ..models.event import Event, EventStatus
from ..models.ids import next_id
from ..models.seat import Seat


class EventService:
    def __init__(self, store):
        self.store = store

    def create_event(self, name, total_seats, price):
        if not name or not total_seats or not price or price < 0:
            raise ValidationError()

        event = Event(name, total_seats, price)
        self.store.add_event(event)
        for i in range(total_seats):
            seat = Seat(next_id("seat"), event.id, i + 1, price)
            self.store.add_seat(seat)
            event.seat_ids.append(seat.id)
        return event

    def publish_event(self, event_id):
        event = self.get_event(event_id)
        if event.status != EventStatus.DRAFT:
            raise InvalidStateError()
        event.status = EventStatus.PUBLISHED
        return event

    def cancel_event(self, event_id):
        event = self.get_event(event_id)
        if event.status == EventStatus.CANCELLED:
            raise InvalidStateError()
        event.status = EventStatus.CANCELLED
        return event

    def get_event(self, event_id):
        event = self.store.get_event(event_id)
        if not event:
            raise NotFoundError()
        return event

    def list_events(self, status=None):
        events = list(self.store.events.values())
        if status is not None:
            events = [e for e in events if e.status == status]
        return events

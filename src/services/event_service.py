from ..models.event import Event, EventStatus
from ..models.ids import next_id
from ..models.seat import Seat


class EventService:
    def __init__(self, store):
        self.store = store

    def create_event(self, name, total_seats, price):
        event = Event(name, total_seats, price)
        self.store.add_event(event)
        for i in range(total_seats):
            seat = Seat(next_id("seat"), event.id, i + 1, price)
            self.store.add_seat(seat)
            event.seat_ids.append(seat.id)
        return event

    def publish_event(self, event_id):
        event = self.get_event(event_id)
        event.status = EventStatus.PUBLISHED
        return event

    def cancel_event(self, event_id):
        event = self.get_event(event_id)
        event.status = EventStatus.CANCELLED
        return event

    def get_event(self, event_id):
        return self.store.get_event(event_id)

    def list_events(self, status=None):
        events = list(self.store.events.values())
        if status is not None:
            events = [e for e in events if e.status == status]
        return events

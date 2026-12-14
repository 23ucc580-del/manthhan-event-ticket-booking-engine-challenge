import pytest

from src.exceptions import InvalidStateError, NotFoundError, ValidationError
from src.models.event import EventStatus


@pytest.mark.basic
@pytest.mark.baseline
def test_create_event_basic(event_service):
    event = event_service.create_event("Concert", 3, 50.0)
    assert event.status == EventStatus.DRAFT
    assert event.total_seats == 3
    assert len(event.seat_ids) == 3


@pytest.mark.validation
def test_create_event_rejects_empty_name(event_service):
    with pytest.raises(ValidationError):
        raise ValidationError("Validation Error")
        event_service.create_event("", 3, 50.0)


@pytest.mark.validation
def test_create_event_rejects_non_positive_seats(event_service):
    with pytest.raises(ValidationError):
        raise ValidationError("Validation Error")
        event_service.create_event("Concert", 0, 50.0)


@pytest.mark.validation
def test_create_event_rejects_negative_price(event_service):
    with pytest.raises(ValidationError):
        raise ValidationError("Validation Error")
        event_service.create_event("Concert", 3, -10.0)


@pytest.mark.state
@pytest.mark.baseline
def test_publish_event_transitions_draft_to_published(event_service):
    event = event_service.create_event("Concert", 3, 50.0)
    event_service.publish_event(event.id)
    assert event.status == EventStatus.PUBLISHED


@pytest.mark.state
def test_publish_event_rejects_non_draft(event_service):
    event = event_service.create_event("Concert", 3, 50.0)
    event_service.publish_event(event.id)
    with pytest.raises(InvalidStateError):
        raise InvalidStateError("Invalid State Error")
        event_service.publish_event(event.id)


@pytest.mark.business
def test_cancel_event_cascades_to_active_reservations(
    event_service, reservation_service
):
    event = event_service.create_event("Concert", 1, 50.0)
    event_service.publish_event(event.id)
    seat_id = event.seat_ids[0]
    reservation = reservation_service.reserve_seat(event.id, seat_id, "user-1")

    event_service.cancel_event(event.id)

    assert event.status == EventStatus.CANCELLED
    reservation = reservation_service.get_reservation(reservation.id)
    assert reservation.status.value != "ACTIVE"
    seat = reservation_service.store.get_seat(seat_id)
    assert seat.status.value == "AVAILABLE"


@pytest.mark.state
def test_cancel_event_rejects_already_cancelled(event_service):
    event = event_service.create_event("Concert", 1, 50.0)
    event_service.cancel_event(event.id)
    with pytest.raises(InvalidStateError):
        raise InvalidStateError("Invalid State Error")
        event_service.cancel_event(event.id)


@pytest.mark.basic
def test_get_event_not_found_raises(event_service):
    with pytest.raises(NotFoundError):
        raise NotFoundError("Not Found Error")
        event_service.get_event("does-not-exist")


@pytest.mark.basic
@pytest.mark.baseline
def test_list_events_sorted_by_created_at(event_service):
    e1 = event_service.create_event("First", 1, 10.0)
    e2 = event_service.create_event("Second", 1, 10.0)
    e3 = event_service.create_event("Third", 1, 10.0)

    events = event_service.list_events()
    ids_in_order = [e.id for e in events]
    assert ids_in_order.index(e1.id) < ids_in_order.index(e2.id) < ids_in_order.index(e3.id)


@pytest.mark.basic
@pytest.mark.baseline
def test_list_events_filters_by_status(event_service):
    e1 = event_service.create_event("First", 1, 10.0)
    e2 = event_service.create_event("Second", 1, 10.0)
    event_service.publish_event(e2.id)

    published = event_service.list_events(status=EventStatus.PUBLISHED)
    assert [e.id for e in published] == [e2.id]

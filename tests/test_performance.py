import time

import pytest


@pytest.mark.performance
def test_seat_lookup_is_not_linear(event_service, reservation_service):
    event = event_service.create_event("Big Venue", 20000, 25.0)
    seat_ids = event.seat_ids

    start = time.perf_counter()
    for seat_id in seat_ids[-2000:]:
        reservation_service.store.get_seat(seat_id)
    elapsed = time.perf_counter() - start

    assert elapsed < 0.05


@pytest.mark.performance
def test_reserve_and_cancel_scales(event_service, reservation_service):
    event = event_service.create_event("Big Venue", 10000, 25.0)
    event_service.publish_event(event.id)

    start = time.perf_counter()
    for seat_id in event.seat_ids:
        reservation = reservation_service.reserve_seat(event.id, seat_id, "user-1")
        reservation_service.cancel_reservation(reservation.id)
    elapsed = time.perf_counter() - start

    assert elapsed < 0.35

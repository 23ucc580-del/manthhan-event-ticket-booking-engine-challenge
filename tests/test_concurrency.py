from concurrent.futures import ThreadPoolExecutor

import pytest

from src.exceptions import InvalidStateError
from src.models.reservation import ReservationStatus


@pytest.mark.concurrency
def test_concurrent_reservation_only_one_wins(reservation_service, published_event):
    seat_id = published_event.seat_ids[0]

    def try_reserve(user_id):
        try:
            return reservation_service.reserve_seat(published_event.id, seat_id, user_id)
        except InvalidStateError:
            return None

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(try_reserve, [f"user-{i}" for i in range(20)]))

    successes = [r for r in results if r is not None]
    assert len(successes) == 1

    active = [
        r
        for r in reservation_service.store.reservations.values()
        if r.seat_id == seat_id and r.status == ReservationStatus.ACTIVE
    ]
    assert len(active) == 1


@pytest.mark.concurrency
def test_concurrent_booking_same_reservation_only_one_wins(
    reservation_service, booking_service, published_event
):
    seat_id = published_event.seat_ids[0]
    reservation = reservation_service.reserve_seat(published_event.id, seat_id, "user-1")

    def try_book(_):
        try:
            return booking_service.create_booking(reservation.id, "user-1")
        except InvalidStateError:
            return None

    with ThreadPoolExecutor(max_workers=20) as pool:
        results = list(pool.map(try_book, range(20)))

    successes = [r for r in results if r is not None]
    assert len(successes) == 1

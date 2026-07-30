import pytest

from src.repositories.datastore import DataStore
from src.services.booking_service import BookingService
from src.services.event_service import EventService
from src.services.payment_service import PaymentService
from src.services.reservation_service import ReservationService

WEIGHTS = {
    "basic": 1,
    "validation": 2,
    "business": 3,
    "state": 4,
    "concurrency": 5,
    "performance": 5,
}


@pytest.fixture
def store():
    return DataStore()


@pytest.fixture
def event_service(store):
    return EventService(store)


@pytest.fixture
def reservation_service(store, event_service):
    return ReservationService(store, event_service)


@pytest.fixture
def payment_service(store):
    return PaymentService(store)


@pytest.fixture
def booking_service(store, payment_service):
    return BookingService(store, payment_service)


@pytest.fixture
def published_event(event_service):
    event = event_service.create_event("Concert", 5, 100.0)
    event_service.publish_event(event.id)
    return event


def pytest_terminal_summary(terminalreporter, exitstatus, config):
    passed = terminalreporter.stats.get("passed", [])
    failed = terminalreporter.stats.get("failed", []) + terminalreporter.stats.get("error", [])

    def weight_of(report):
        keywords = getattr(report, "keywords", {})
        if "baseline" in keywords:
            return 0
        for marker, weight in WEIGHTS.items():
            if marker in keywords:
                return weight
        return 0

    earned = sum(weight_of(r) for r in passed)
    possible = earned + sum(weight_of(r) for r in failed)
    terminalreporter.write_sep("=", f"weighted score: {earned}/{possible}")

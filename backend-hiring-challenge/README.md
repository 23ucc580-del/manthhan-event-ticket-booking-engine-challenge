# Event Ticket Booking Engine

## Problem Statement

This module manages seat reservations and bookings for an event ticketing platform.

The system supports multiple events, each containing multiple seats. Users can reserve
seats, complete bookings, cancel bookings, and release reserved seats.

The project already contains a core implementation, but it is **intentionally incomplete
and contains several defects**.

The repository includes implementations for:

- Event management
- Seat management
- Reservation management
- Booking management
- Payment processing
- Reservation expiration

However, the implementation is not production ready and currently fails many tests.

**Your task is to identify and fix all issues so that as many tests as possible pass.**

The project contains various kinds of issues, including (but not limited to):

- Logical bugs
- Incorrect business rules
- Missing implementations
- Invalid state transitions
- Race conditions
- Performance issues
- Algorithmic mistakes
- Exception handling bugs

Each test has a different score weight. Your final score is the weighted sum of all
passing tests.

## Repository Structure

```
backend-hiring-challenge/
  src/
    exceptions.py
    models/
      ids.py
      event.py
      seat.py
      reservation.py
      booking.py
    repositories/
      datastore.py
    services/
      event_service.py
      reservation_service.py
      booking_service.py
      payment_service.py
    workers/
      reservation_expiry_worker.py
  tests/
    conftest.py
    test_events.py
    test_reservations.py
    test_bookings.py
    test_payments.py
    test_concurrency.py
    test_performance.py
```

## Domain

### Event

`DRAFT` → `PUBLISHED` → `COMPLETED` / `CANCELLED`

### Seat

`AVAILABLE` → `RESERVED` → `BOOKED`

### Reservation

`ACTIVE` → `EXPIRED` / `CANCELLED`. Reservations automatically expire after a configurable
duration.

### Booking

`PENDING` → `CONFIRMED` → `CANCELLED`

## Candidate Objective

- The project builds successfully.
- Most methods already exist — you are not expected to redesign the architecture.
- Your objective is to make as many tests pass as possible.
- You may modify any production code under `src/`.
- **You must not modify the provided tests under `tests/`.**

## Categories of Issues

| Category | Weight |
|---|---|
| Basic correctness | 1 |
| Validation | 2 |
| Business logic | 3 |
| State management | 4 |
| Concurrency | 5 |
| Performance | 5 |

## Running Tests

```bash
uv sync
uv run pytest
```

Run a specific subset:

```bash
uv run pytest -k reservation
uv run pytest -m concurrency
```

The test run prints a weighted score summary at the end.

## Submission

1. Create a branch from this repository.
2. Fix as many issues as possible.
3. Ensure all passing tests succeed locally.
4. Push your solution before the deadline.

Your latest successful submission will be considered for evaluation.

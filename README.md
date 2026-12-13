# Event Ticket Booking Engine Challenge

## Problem Statement:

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
- Payment processing (including multiple payment methods)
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
passing tests. Some tests are marked `baseline` — they already pass on the untouched
starter code and are worth **0 points**; they exist as a sanity check, not as something
you need to "solve."

## Setup

### 1. Install `uv`

`uv` is the package/dependency manager this project uses.

**macOS / Linux:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Verify it installed:
```bash
uv --version
```

(Already have Python and prefer `pipx`/`brew`? `pipx install uv` or `brew install uv` both work too.)

### 2. Install project dependencies

From the repository root:
```bash
uv sync
```

This creates a `.venv/` and installs everything needed — no manual virtualenv
activation required, `uv run` handles it for you.

### 3. Confirm it works

```bash
uv run pytest
```

You should see a mix of passing and failing tests, plus a `weighted score: X/Y` line at
the end. That's your starting point.

## Repository Structure

```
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
    payment_methods.py
  workers/
    reservation_expiry_worker.py
tests/
  conftest.py
  test_events.py
  test_reservations.py
  test_bookings.py
  test_payments.py
  test_payment_methods.py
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

## Understanding the Codebase

Read the tests before you read the code — they're the specification. Each `test_*.py`
file describes, in executable form, what the corresponding module is supposed to
guarantee. If a test fails, that's telling you a rule the code isn't honoring yet.

Below is what each piece is *responsible for*. This tells you the job of each file, not
how to do that job — that part is on you.

**`src/models/`** — plain data holders for `Event`, `Seat`, `Reservation`, and `Booking`,
each with a status enum matching the state diagrams above. These are largely complete;
you're unlikely to need to change them.

**`src/repositories/datastore.py`** — the in-memory store everything else reads and
writes through. It owns lookups by id. Look at how it's queried elsewhere before
assuming its current approach is the right one at scale.

**`src/services/event_service.py`** — owns the event lifecycle: creating an event (with
its seats), moving it through `DRAFT → PUBLISHED → CANCELLED`, and answering "does this
event exist / what state is it in." Read `tests/test_events.py` for what counts as a
valid transition, what counts as invalid input, and what should happen to an event's
seats and reservations when it's cancelled.

**`src/services/reservation_service.py`** — owns temporary seat holds: creating a
reservation, cancelling one, and expiring reservations whose hold has timed out. Read
`tests/test_reservations.py` for which seat states a reservation can legally be created
against, what a cancelled/expired reservation should leave behind, and
`tests/test_concurrency.py` for what must hold true when multiple requests hit the same
seat at once.

**`src/services/booking_service.py`** — turns an active reservation into a confirmed
purchase, and handles cancelling a booking afterward. Read `tests/test_bookings.py` for
which reservations are eligible to be booked, who's allowed to book them, and what a
failed payment or a cancellation should leave behind. `tests/test_concurrency.py` also
covers what must hold true if the same reservation is booked from two places at once.

**`src/services/payment_service.py`** — charges and refunds a booking. Read
`tests/test_payments.py` for what should happen on a mismatched amount, a missing
booking, or a refund attempted twice.

**`src/services/payment_methods.py`** — a small strategy-pattern layer: a common
`PaymentMethod` interface with one fully working implementation (`CardPayment`) and two
unimplemented ones (`UPIPayment`, `NetBankingPayment`). Each unimplemented class has a
docstring stating the exact rule it needs to enforce and the shape of a successful vs.
failed result — `CardPayment` in the same file is your reference for how that contract
should be fulfilled. Read `tests/test_payment_methods.py` to see it exercised.

**`src/workers/reservation_expiry_worker.py`** — a background loop that periodically
expires reservations. Think about what could go wrong if this runs at the same moment
someone is booking the reservation it's about to expire.

You are not expected to add new files, introduce new abstractions, or restructure the
service layer. Every fix lives inside the existing methods.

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

Run everything:
```bash
uv run pytest
```

Run a single test file:
```bash
uv run pytest tests/test_reservations.py
```

Run a single test function:
```bash
uv run pytest tests/test_reservations.py::test_cancel_reservation_releases_seat
```

Run by keyword (matches test/file names):
```bash
uv run pytest -k reservation
```

Run by category marker:
```bash
uv run pytest -m concurrency
uv run pytest -m performance
```

Add `-v` to any of the above for per-test output instead of dots.

The test run prints a weighted score summary at the end.

## Submission

1. Create a branch from this repository.
2. Fix as many issues as possible.
3. Ensure all passing tests succeed locally.
4. Push your solution before the deadline.

Your latest successful submission will be considered for evaluation.

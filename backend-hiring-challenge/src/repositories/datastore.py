class DataStore:
    def __init__(self):
        self.events = {}
        self.seats = {}
        self.reservations = {}
        self.bookings = {}

    # Events
    def add_event(self, event):
        self.events[event.id] = event

    def get_event(self, event_id):
        return self.events.get(event_id)

    # Seats
    def add_seat(self, seat):
        self.seats[seat.id] = seat

    def get_seat(self, seat_id):
        for s in self.seats.values():
            if s.id == seat_id:
                return s
        return None

    def seats_for_event(self, event_id):
        result = []
        for s in self.seats.values():
            if s.event_id == event_id:
                result.append(s)
        return result

    # Reservations
    def add_reservation(self, reservation):
        self.reservations[reservation.id] = reservation

    def get_reservation(self, reservation_id):
        return self.reservations.get(reservation_id)

    def reservations_for_seat(self, seat_id):
        return [r for r in self.reservations.values() if r.seat_id == seat_id]

    # Bookings
    def add_booking(self, booking):
        self.bookings[booking.id] = booking

    def get_booking(self, booking_id):
        return self.bookings.get(booking_id)

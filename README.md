# BookIt — Hotel & Flight Booking Backend

A production-style backend that lets users search hotels and flights, hold a
seat/room temporarily, and confirm a booking — without double-booking the
same resource, even under concurrent requests.

This project exists to **practice system design and DSA concepts** inside a
real, runnable backend, not just to ship CRUD endpoints.

## Why This Project (vs. a simple CRUD app)

A to-do list or a food-delivery "task" app teaches you Django basics. A
booking system forces you to deal with problems that real companies
(Airbnb, MakeMyTrip, IRCTC, Skyscanner) actually solve every day:

- What happens if **two users click "Book" on the last room at the same
  millisecond**?
- How do you let a user **hold a seat for 10 minutes** during checkout
  without permanently blocking it for everyone else?
- How do you **search availability across a date range** efficiently
  instead of checking every day one by one?
- How do you find a **cheapest/fastest flight with layovers**, which is a
  graph problem, not a simple filter?
- How do you keep search results **fast with Redis** while making sure they
  don't go stale the moment someone books?

Every one of these maps to a specific, well-known system design / DSA
concept. This repo implements each one in isolation, with comments
explaining *why*, so it doubles as a learning reference.

## Tech Stack

| Layer | Choice | Reason |
|---|---|---|
| Framework | Django + Django REST Framework | Batteries-included ORM, auth, admin |
| Database | PostgreSQL | Row-level locking (`SELECT ... FOR UPDATE`), range types, indexing |
| Cache | Redis | Search result caching, distributed lock for holds |
| Background tasks | Celery + Redis broker | Hold expiry, async notifications |
| Containerization | Docker + docker-compose | One-command local environment |
| Auth | JWT (SimpleJWT) | Stateless auth for API clients |

## Project Modules

```
accounts/    -> users, JWT auth
hotels/      -> Hotel, Room, RoomAvailability, search
flights/     -> Airport, Flight, Seat, route search
bookings/    -> Booking, BookingHold, locking + Celery tasks
docs/        -> this documentation set
```

## Documentation Index

- [`SYSTEM_DESIGN.md`](./SYSTEM_DESIGN.md) — architecture, request flow,
  concurrency strategy, caching strategy
- [`DATA_MODEL.md`](./DATA_MODEL.md) — ER diagram and table-by-table
  explanation
- [`CONCEPTS.md`](./CONCEPTS.md) — every DSA / system design concept used,
  explained from first principles with the exact code location
- [`API_REFERENCE.md`](./API_REFERENCE.md) — all endpoints, request/response
  shapes
- [`SETUP.md`](./SETUP.md) — how to run locally with Docker

## Quick Start

```bash
git clone <your-repo-url>
cd bookit
cp .env.example .env
docker-compose up --build
```

API will be available at `http://localhost:8000/api/`.
Admin panel at `http://localhost:8000/admin/`.

## Status

This is a learning/portfolio project. The focus is **correctness under
concurrency** and **clarity of code**, not feature completeness (e.g.
payments are mocked, not integrated with a real gateway).

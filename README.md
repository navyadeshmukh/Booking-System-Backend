# BookIt — Hotel & Flight Booking Backend

A backend that lets users search hotels and flights, hold a
seat/room temporarily, and confirm a booking without double-booking the
same resource, even under concurrent requests.

## Tech Stack

| Layer | Choice | Reason |
|---|---|---|
| Framework | Django + Django REST Framework | Batteries-included ORM, auth, admin |
| Database | PostgreSQL (Production) / SQLite (Local) | Row-level locking (`SELECT ... FOR UPDATE`), indexing |
| Cache | Redis | Search result caching, distributed lock for holds |
| Background tasks | Celery + Redis broker | Hold expiry, async notifications |
| Auth | JWT (SimpleJWT) | Stateless auth for API clients |

## Project Modules

```
accounts/    -> users, JWT auth
hotels/      -> Hotel, Room, RoomAvailability, search
flights/     -> Airport, Flight, Seat, route search
bookings/    -> Booking, BookingHold, locking + Celery tasks
```

## API Reference (Endpoints)

Below are the major API endpoints configured in the application, including the request method, authorization level, and functional scope.

### 🔑 Accounts & Authentication
| HTTP Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` / `POST` | `/accounts/register/` | Public | Displays registration form / registers a new customer profile. |
| `GET` / `POST` | `/accounts/login/` | Public | Authenticates credentials and starts user sessions. |
| `GET` | `/accounts/logout/` | Authenticated | Terminates active session and deletes cookies. |
| `GET` / `POST` | `/accounts/profile/` | Authenticated | Renders user profile page and saves updates. |

### 🏨 Hotels & Availability
| HTTP Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/hotels/` | Public | Search and list hotels. Supported search query parameters: `?city=<name>` and `?rating=<1-5>`. |
| `GET` | `/hotels/<id>/` | Public | Detailed view of a hotel, including its available rooms. |

### ✈️ Flights & Seats
| HTTP Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/flights/` | Public | List flights. Supported query search parameters: `?origin=<city>` and `?destination=<city>`. |
| `GET` | `/flights/<id>/` | Public | Detail view of flight details and schedules. |

### 📅 Bookings & Dashboards
| HTTP Method | Endpoint | Auth Required | Description |
|---|---|---|---|
| `GET` | `/bookings/dashboard/` | Authenticated | **Regular Users:** View user-specific bookings.<br>**Admins:** View global stats (Registered Users count, Global Hotel/Flight bookings count) and list of all bookings in the system. |
| `GET` | `/bookings/<id>/<type>/` | **Admin Only** | View details of a specific hotel, flight, or package booking. |
| `GET` / `POST` | `/bookings/<id>/<type>/cancel/` | Authenticated | Cancel a booking. Regular users can only cancel their own; **Admins can cancel any booking**. |

## Quick Start

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd Booking-System-Backend
```

### 2. Set Up Virtual Environment
Activate your existing Python virtual environment or create a new one:
```bash
# To create a new virtual environment:
python3 -m venv venv

# To activate (macOS/Linux):
source venv/bin/activate

# To activate (Windows):
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```
By default, the project is configured to use SQLite for development (`DATABASE_URL=sqlite:///db.sqlite3`).

### 5. Run Database Migrations
```bash
python manage.py migrate
```

### 6. Generate Sample Seed Data
The project includes management commands to seed sample data:
```bash
python manage.py generate_hotels
python manage.py generate_flights
```

### 7. Run the Development Server
```bash
python manage.py runserver
```

API will be available at `http://127.0.0.1:8000/api/`.
Admin panel at `http://127.0.0.1:8000/admin/`.

## Status

This is a learning/portfolio project. The focus is **correctness under
concurrency** and **clarity of code**, not feature completeness (e.g.
payments are mocked, not integrated with a real gateway).

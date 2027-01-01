## 2026-12-28
- **Scope & Setup:** Set up the Hotel Room Reservations MVP under `C:\Programming` (without authentication) and linked it to `JS99-byte/project-1013687`.
- **AI Assistance:** Step-by-step guidance on project structure, schema design, and initial file setup.
- **Files Created:**
  - `schema.sql` — Defined `guests`, `rooms`, and `reservations` tables with foreign keys (`ON DELETE CASCADE`) and constraints.
  - `helpers.py` — Added `get_db()` with `sqlite3.Row` and `PRAGMA foreign_keys = ON`.
  - `templates/layout.html` — Base template with Jinja `{% block content %}`.
  - `app.py` — Initial `/` and `/rooms` routes reading seeded rooms from `hotel.db`.
- **Verification:** Ran Flask locally on `127.0.0.1:5000` (system Python) and confirmed `/rooms` rendered seeded data.

## 2026-12-29
- **AI Assistance:** Guided the booking workflow, `reserve.html` form, overlap SQL logic, guest lookup, and Git staging/pushing.
- **Files Created / Modified:**
  - `templates/rooms.html` — Added `Book` links to `/reserve/<int:room_id>`.
  - `templates/reserve.html` — Added reservation form (`name`, `email`, `phone`, `check_in`, `check_out`) and error display.
  - `app.py` — Implemented `/reserve/<int:room_id>` (`GET`/`POST`) with 404 check, validation, overlap query, guest upsert by email, and insert into `reservations`.
- **Testing & Checks:**
  - Confirmed `.vscode/settings.json` only pointed to system Python.
  - Tested booking Room 101 (`2027-01-01` to `2027-01-03`) and verified overlapping dates returned `"Room is already booked for those dates."`
- **Git Backup:** Pushed `AI_Log.md`, `app.py`, `templates/layout.html`, `templates/reserve.html`, and `templates/rooms.html` as commit `66a46cf` (`"Add reservation booking flow and overlap check"`), keeping `.vscode/` and `__pycache__/` excluded.

## 2027-01-01
- **AI Assistance:** Reviewed final MVP wiring across backend helpers, templates, client-side JavaScript, and Git ignore rules before smoke testing.
- **Files Created / Modified:**
  - `helpers.py` — Added `fetch_room_booking_counts(conn)` using a `LEFT JOIN` from `rooms` to `reservations`, `COUNT(r.id)`, and `GROUP BY rm.id` ordered by `room_number`.
  - `app.py` — Wired the `/summary` route to render room reservation counts from `fetch_room_booking_counts()`.
  - `templates/layout.html` — Added the `Summary` navigation link (`url_for('summary')`) and loaded `static/app.js`.
  - `templates/summary.html` — Created the Booking Summary table displaying room number, type, nightly price, and total bookings.
  - `static/app.js` — Added a `DOMContentLoaded` submit listener on cancel forms to show a confirmation dialog and cancel submission via `event.preventDefault()` if dismissed.
  - `.gitignore` — Kept local/cache artifacts (`.vscode/`, `__pycache__/`, and `hotel.db`) ignored from tracking.
- **Testing & Checks:**
  - Verified `git status` showed only intended source/config edits before staging.
  - Ran the Chrome smoke test: confirmed `/summary` counts (including `0` for unbooked rooms), `/rooms` sorting, valid reservation creation, overlapping-date rejection, and `/reservations` cancel confirmation (both dismissing to keep the row and confirming to delete it).
- **Git Backup:** Staged, committed, and pushed the updates as commit `ecc867f` (`"Add summary route, booking counts helper, and cancel confirmation"`) to `origin/main` on `JS99-
## 2026-12-28
- **Scope & Setup:** Decided on a focused MVP for the Hotel Room Reservations web app (dropped login/logout to keep it manageable), organized project files under `C:\Programming`, and linked the local folder to the GitHub repository (`JS99-byte/project-1013687`).
- **AI Assistance:** Used AI as a step-by-step tutor to plan the project structure, design the database schema, and write boilerplate code while reviewing how each file connects.
- **Files Created:**
  - `schema.sql` — Defined the `guests`, `rooms`, and `reservations` tables with foreign keys (`ON DELETE CASCADE`) and basic constraints.
  - `helpers.py` — Added `get_db()` to connect to `hotel.db` using `sqlite3.Row` and enable `PRAGMA foreign_keys = ON`.
  - `templates/layout.html` — Set up the base HTML template using Jinja `{% block content %}`.
  - `app.py` — Added initial `/` and `/rooms` routes to query seeded rooms from `hotel.db`.
- **Verification:** Confirmed Flask ran locally on `127.0.0.1:5000` (using system Python without a `.venv`) and `/rooms` rendered the seeded room data.

## 2026-12-29
- **AI Assistance:** Used AI to guide the implementation of the booking workflow, generate the initial `reserve.html` form and `/reserve/<int:room_id>` route logic, explain the SQL overlap check and guest lookup, and troubleshoot Git staging/pushing.
- **Files Created / Modified:**
  - `templates/rooms.html` — Updated the room list to include a `Book` link pointing to `/reserve/{{ room['id'] }}` for each room.
  - `templates/reserve.html` — Created the reservation form extending `layout.html` with inputs matching `schema.sql` (`name`, `email`, `phone`, `check_in`, `check_out`) and an error message display.
  - `app.py` — Added Flask imports (`abort`, `redirect`, `request`, `url_for`) and implemented `@app.route("/reserve/<int:room_id>", methods=["GET", "POST"])` to handle room lookup (`404` if missing), required-field and date validation (`check_out > check_in`), overlap checking (`NOT (check_out <= ? OR check_in >= ?)`), guest lookup/update or insert by `email`, and saving the reservation to `hotel.db`.
- **Testing & Checks:**
  - Checked `.vscode/settings.json` and confirmed it only points VS Code to system Python.
  - Tested clicking `Book` on Room 101, submitting a booking (`2027-01-01` to `2027-01-03`), and verifying it saved and redirected back to `/rooms`.
  - Re-submitted overlapping dates on Room 101 and verified the conflict check returned `"Room is already booked for those dates."`
- **Git Backup:** Staged and pushed only the relevant source files (`AI_Log.md`, `app.py`, `templates/layout.html`, `templates/reserve.html`, `templates/rooms.html`) as commit `66a46cf` (`"Add reservation booking flow and overlap check"`) to `origin/main`, leaving `.vscode/` and `__pycache__/` untracked.
- **Next Steps:** Build `/reservations` to view and cancel bookings, then add styling in `static/styles.css` and navigation links in `templates/layout.html`.

## 2027-01-01
- **AI Assistance:** Used AI tutoring to review SQL alignment in `/reservations`, switch `reserve()` form reads to `.get()`, add `POST /reservations/<res_id>/cancel`, wire `selection_sort_rooms()` into `/rooms`, and draft docs/CSS.
- **Files Modified:**
  - `app.py` — Aligned `/reservations` query, tightened `try/finally` DB cleanup, used `.get()` in `reserve()`, and added `cancel_reservation()`.
  - `helpers.py` — Added `selection_sort_rooms()` for sorting room rows by price or room number.
  - `templates/layout.html`, `templates/rooms.html`, `templates/reservations.html` — Added navigation, sort links, and the reservations table with cancel forms.
  - `static/styles.css`, `.gitignore`, `README.md` — Added starter styling, ignore rules, and setup/route documentation.
- **Testing & Checks:** Code review complete; full browser smoke test (sorting, booking, overlap conflict, cancel) still to run before final commit.
- **Next Steps:** Run the Chrome smoke test, commit remaining changes to `origin/main`, and review defense talking points.
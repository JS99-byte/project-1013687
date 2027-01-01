# project-1013687

## Hotel Room Reservations

A web application built with Python, Flask, and SQLite for browsing rooms, creating reservations with overlap detection, viewing bookings via SQL joins, cancelling reservations, and checking booking counts per room.

## Project Structure

- `app.py` : Flask routes (`/`, `/rooms`, `/reserve/<int:room_id>`, `/reservations`, `/reservations/<int:res_id>/cancel`, `/summary`), validation, and overlap checks
- `helpers.py` : SQLite connection helper (`get_db()`), custom `selection_sort_rooms()` algorithm, and `fetch_room_booking_counts()` aggregate query
- `schema.sql` : Database schema for `guests`, `rooms`, and `reservations`
- `templates/` : `layout.html`, `rooms.html`, `reserve.html`, `reservations.html`, and `summary.html`
- `static/` : `styles.css` (layout and table styling) and `app.js` (cancel confirmation prompt)
- `AI_Log.md` : Record of AI-assisted development and review

## Setup & Run (Windows PowerShell)

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
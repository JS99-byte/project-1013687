# project-1013687

# Hotel Room Reservations

A web application built with Python, Flask, and SQLite for browsing rooms, creating reservations with overlap detection, viewing bookings via SQL joins, and cancelling reservations.

## Project Structure

- `app.py`: Flask routes and request validation
- `helpers.py`: SQLite connection helper (`get_db()`) and custom `selection_sort_rooms()` algorithm
- `schema.sql`: Database schema for `guests`, `rooms`, and `reservations`
- `templates/`: `layout.html`, `rooms.html`, `reserve.html`, and `reservations.html`
- `static/styles.css`: Layout and table styling
- `AI_Log.md`: Record of AI-assisted review and tutoring

## Setup & Run (Windows PowerShell)

1. Install dependencies:
   ```powershell
   pip install -r requirements.txt
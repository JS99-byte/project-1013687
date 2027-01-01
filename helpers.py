import sqlite3

DB_PATH = "hotel.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def selection_sort_rooms(rooms, key="price_per_night", reverse=False):
    """Sort room rows/dicts using selection sort and return a new list."""
    items = list(rooms)
    n = len(items)

    for i in range(n):
        best_idx = i
        for j in range(i + 1, n):
            left = items[j][key]
            right = items[best_idx][key]
            if reverse:
                is_better = left > right
            else:
                is_better = left < right
            if is_better:
                best_idx = j

        if best_idx != i:
            items[i], items[best_idx] = items[best_idx], items[i]

    return items


def fetch_room_booking_counts(conn):
    """Return each room and its total number of reservations."""
    return conn.execute(
        """
        SELECT
            rm.room_number,
            rm.room_type,
            rm.price_per_night,
            COUNT(r.id) AS total_bookings
        FROM rooms rm
        LEFT JOIN reservations r ON rm.id = r.room_id
        GROUP BY rm.id
        ORDER BY rm.room_number
        """
    ).fetchall()
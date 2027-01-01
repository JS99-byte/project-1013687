import sqlite3

DB_PATH = "hotel.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def selection_sort_rooms(rooms, key="price_per_night", reverse=False):
    """Sort room rows/dicts in place using selection sort and return the list."""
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
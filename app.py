from flask import Flask, abort, redirect, render_template, request, url_for
from helpers import fetch_room_booking_counts, get_db, selection_sort_rooms
app = Flask(__name__)


@app.route("/")
def home():
    return "Hotel Reservations app is running"


@app.route("/rooms")
def rooms():
    sort = request.args.get("sort", "room_number")
    conn = get_db()
    try:
        rows = conn.execute("SELECT * FROM rooms").fetchall()
    finally:
        conn.close()

    if sort == "price_desc":
        rows = selection_sort_rooms(rows, key="price_per_night", reverse=True)
    elif sort == "price":
        rows = selection_sort_rooms(rows, key="price_per_night", reverse=False)
    else:
        rows = selection_sort_rooms(rows, key="room_number", reverse=False)

    return render_template("rooms.html", rooms=rows, sort=sort)


@app.route("/reserve/<int:room_id>", methods=["GET", "POST"])
def reserve(room_id):
    conn = get_db()
    try:
        room = conn.execute(
            "SELECT * FROM rooms WHERE id = ?",
            (room_id,),
        ).fetchone()
        if room is None:
            abort(404)

        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip().lower()
            phone = request.form.get("phone", "").strip()
            check_in = request.form.get("check_in", "").strip()
            check_out = request.form.get("check_out", "").strip()

            if not name or not email or not check_in or not check_out:
                return render_template(
                    "reserve.html",
                    room=room,
                    error="Please fill out all required fields.",
                )

            if check_out <= check_in:
                return render_template(
                    "reserve.html",
                    room=room,
                    error="Check-out must be after check-in.",
                )

            conflict = conn.execute(
                """
                SELECT 1 FROM reservations
                WHERE room_id = ?
                  AND NOT (check_out <= ? OR check_in >= ?)
                """,
                (room_id, check_in, check_out),
            ).fetchone()
            if conflict:
                return render_template(
                    "reserve.html",
                    room=room,
                    error="Room is already booked for those dates.",
                )

            guest = conn.execute(
                "SELECT id FROM guests WHERE email = ?",
                (email,),
            ).fetchone()
            if guest:
                guest_id = guest["id"]
                if phone:
                    conn.execute(
                        "UPDATE guests SET name = ?, phone = ? WHERE id = ?",
                        (name, phone, guest_id),
                    )
            else:
                cur = conn.execute(
                    "INSERT INTO guests (name, email, phone) VALUES (?, ?, ?)",
                    (name, email, phone or None),
                )
                guest_id = cur.lastrowid

            conn.execute(
                """
                INSERT INTO reservations (guest_id, room_id, check_in, check_out)
                VALUES (?, ?, ?, ?)
                """,
                (guest_id, room_id, check_in, check_out),
            )
            conn.commit()
            return redirect(url_for("reservations"))

        return render_template("reserve.html", room=room)
    finally:
        conn.close()


@app.route("/reservations")
def reservations():
    conn = get_db()
    try:
        rows = conn.execute(
            """
            SELECT
                r.id AS id,
                rm.room_number,
                g.name AS guest_name,
                g.email AS guest_email,
                r.check_in,
                r.check_out
            FROM reservations r
            JOIN guests g ON r.guest_id = g.id
            JOIN rooms rm ON r.room_id = rm.id
            ORDER BY r.check_in, r.id
            """
        ).fetchall()
        return render_template("reservations.html", reservations=rows)
    finally:
        conn.close()


@app.route("/reservations/<int:res_id>/cancel", methods=["POST"])
def cancel_reservation(res_id):
    conn = get_db()
    try:
        cur = conn.execute("DELETE FROM reservations WHERE id = ?", (res_id,))
        conn.commit()
        if cur.rowcount == 0:
            abort(404)
        return redirect(url_for("reservations"))
    finally:
        conn.close()


@app.route("/summary")
def summary():
    conn = get_db()
    try:
        counts = fetch_room_booking_counts(conn)
        return render_template("summary.html", counts=counts)
    finally:
        conn.close()


if __name__ == "__main__":
    app.run(debug=True)
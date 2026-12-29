from flask import Flask, abort, redirect, render_template, request, url_for
from helpers import get_db

app = Flask(__name__)

@app.route("/")
def home():
    return "Hotel Reservations app is running"
@app.route("/rooms")
def rooms():
    conn = get_db()
    rows = conn.execute("SELECT * FROM rooms ORDER BY room_number").fetchall()
    conn.close()
    return render_template("rooms.html", rooms=rows)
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
            name = request.form["name"].strip()
            email = request.form["email"].strip().lower()
            phone = request.form.get("phone", "").strip()
            check_in = request.form["check_in"]
            check_out = request.form["check_out"]

            if not name or not email or not check_in or not check_out:
                return render_template("reserve.html", room=room, error="Please fill out all required fields.")

            if check_out <= check_in:
                return render_template("reserve.html", room=room, error="Check-out must be after check-in.")

            conflict = conn.execute(
                """
                SELECT 1 FROM reservations
                WHERE room_id = ?
                  AND NOT (check_out <= ? OR check_in >= ?)
                """,
                (room_id, check_in, check_out),
            ).fetchone()
            if conflict:
                return render_template("reserve.html", room=room, error="Room is already booked for those dates.")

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
            return redirect(url_for("rooms"))

        return render_template("reserve.html", room=room)
    finally:
        conn.close()
if __name__ == "__main__":
    app.run(debug=True)
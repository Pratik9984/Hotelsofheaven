from flask import Flask, request, jsonify
from flask_cors import CORS
import smtplib
from email.mime.text import MIMEText
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
CORS(app)

DB_NAME = "Hotel.db"

# -------------------- INITIAL DB SETUP --------------------
def init_db():
    try:
        db_path = os.path.abspath(DB_NAME)
        print(f"Initializing database at: {db_path}")
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Booking table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS booking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                hotel TEXT,
                checkin TEXT,
                checkout TEXT,
                guests INTEGER,
                nights INTEGER,
                totalPrice REAL
            )
        ''')

        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        ''')

        conn.commit()
        conn.close()
        print("Database initialized successfully.")
    except Exception as e:
        print("Error initializing database:", e)

# -------------------- BOOKING SUBMIT --------------------
@app.route('/submit_booking', methods=['POST'])
def submit_booking():
    data = request.get_json()
    name = data.get('name')
    email = data.get('email')
    hotel = data.get('hotel')
    checkin = data.get('checkin')
    checkout = data.get('checkout')
    guests = data.get('guests')
    nights = data.get('nights')
    totalPrice = data.get('totalPrice')

    message_body = f"""
    Hello {name},

    ✅ Your booking at {hotel} is confirmed!

    🏨 Hotel: {hotel}
    📅 Check-in: {checkin}
    📅 Check-out: {checkout}
    👥 Guests: {guests}
    🌙 Nights: {nights}
    💰 Total Price: ₹{totalPrice}

    Thank you for choosing Hotel's Of Haven.
    """

    try:
        # Send email
        msg = MIMEText(message_body)
        msg['Subject'] = f"Booking Confirmation for {hotel}"
        msg['From'] = "hotelsofheaven@gmail.com"
        msg['To'] = email

        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login('hotelsofheaven@gmail.com', 'tqoa iysj bcvx dxrb')  # App Password
            smtp.send_message(msg)

        # Save booking to DB
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO booking (name, email, hotel, checkin, checkout, guests, nights, totalPrice)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (name, email, hotel, checkin, checkout, guests, nights, totalPrice))
        conn.commit()
        conn.close()

        return jsonify({'status': 'success', 'message': 'Booking confirmed and saved.'})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# -------------------- BOOKING ADMIN VIEW --------------------
@app.route('/bookingadmin', methods=['GET'])
def booking_admin():
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM booking ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()

        bookings_list = [dict(row) for row in rows]
        return jsonify({'status': 'success', 'bookings': bookings_list})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# -------------------- REGISTER USER --------------------
@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"status": "error", "message": "All fields required"}), 400

    hashed_password = generate_password_hash(password)

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, hashed_password))
        conn.commit()
        conn.close()
        return jsonify({"status": "success"})
    except sqlite3.IntegrityError:
        return jsonify({"status": "error", "message": "Email already exists"}), 400

# -------------------- LOGIN USER --------------------
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM users WHERE email = ?", (email,))
    result = cursor.fetchone()
    conn.close()

    if result and check_password_hash(result[0], password):
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "error", "message": "Invalid email or password"}), 401

# -------------------- LOGIN ADMIN VIEW --------------------
@app.route('/loginadmin', methods=['GET'])
def login_admin():
    try:
        conn = sqlite3.connect(DB_NAME)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT id, email FROM users ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()

        users_list = [dict(row) for row in rows]
        return jsonify({'status': 'success', 'users': users_list})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# -------------------- RUN APP --------------------
if __name__ == "__main__":
    init_db()  # Ensure tables exist before running app
    app.run(debug=True)

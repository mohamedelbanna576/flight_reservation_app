# database.py
import sqlite3

def create_connection():
    conn = sqlite3.connect('flights.db')
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            flight_number TEXT,
            departure TEXT,
            destination TEXT,
            date TEXT,
            seat_number TEXT
        )
    ''')
    conn.commit()
    conn.close()

def insert_reservation(data):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', data)
    conn.commit()
    conn.close()

def get_all_reservations():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations')
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_reservations_by_name(filter_text):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations WHERE LOWER(name) LIKE ?', (f'%{filter_text.lower()}%',))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_reservation_by_id(res_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM reservations WHERE id = ?', (res_id,))
    row = cursor.fetchone()
    conn.close()
    return row

def update_reservation(res_id, data):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE reservations
        SET name = ?, flight_number = ?, departure = ?, destination = ?, date = ?, seat_number = ?
        WHERE id = ?
    ''', data + (res_id,))
    conn.commit()
    conn.close()

def delete_reservation(res_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM reservations WHERE id = ?', (res_id,))
    conn.commit()
    conn.close()
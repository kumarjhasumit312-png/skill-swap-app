from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_socketio import SocketIO, send, join_room
import mysql.connector
import uuid

app = Flask(__name__)
app.secret_key = 'your_complex_secret_key'
socketio = SocketIO(app)


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="skill_swap_v2_db"
    )


# --- लॉगिन, रजिस्टर और डैशबोर्ड पहले जैसा ही रहेगा, उसमें नीचे दिए रूट्स जोड़ें ---

@app.route('/', methods=['GET', 'POST'])
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email = %s AND password = %s", (email, password))
        user = cursor.fetchone()
        cursor.close()
        conn.close()
        if user:
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return redirect(url_for('dashboard'))
        else:
            return "गलत ईमेल या पासवर्ड!"
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        teach = request.form['teach']
        learn = request.form['learn']
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO users (name, email, password, skill_to_teach, skill_to_learn) VALUES (%s, %s, %s, %s, %s)",
                (name, email, password, teach, learn))
            conn.commit()
            return redirect(url_for('login'))
        except mysql.connector.Error as err:
            return f"Error: {err}"
        finally:
            cursor.close()
            conn.close()
    return render_template('register.html')


@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # यूजर की जानकारी
    cursor.execute("SELECT * FROM users WHERE id = %s", (session['user_id'],))
    current_user = cursor.fetchone()

    # मैचिंग पार्टनर्स
    cursor.execute("SELECT id, name, email, skill_to_teach FROM users WHERE skill_to_teach = %s AND id != %s",
                   (current_user['skill_to_learn'], session['user_id']))
    matches = cursor.fetchall()

    # मिली हुई रिक्वेस्ट्स (Received Requests)
    cursor.execute("""
        SELECT r.id as request_id, u.name, u.email FROM skill_requests r 
        JOIN users u ON r.sender_id = u.id 
        WHERE r.receiver_id = %s AND r.status = 'pending'
    """, (session['user_id'],))
    received_requests = cursor.fetchall()

    # शेड्यूल्ड मीटिंग्स (Scheduled Meetings)
    cursor.execute("""
        SELECT m.id as meeting_id, m.meeting_date, m.meeting_time, m.room_name, u.name as partner_name 
        FROM meetings m
        JOIN skill_requests r ON m.request_id = r.id
        JOIN users u ON (r.sender_id = u.id OR r.receiver_id = u.id)
        WHERE (r.sender_id = %s OR r.receiver_id = %s) AND r.status = 'accepted' AND u.id != %s
    """, (session['user_id'], session['user_id'], session['user_id']))
    meetings = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template('dashboard.html', user=current_user, matches=matches, received_requests=received_requests,
                           meetings=meetings)


# --- नए फीचर्स के रूट्स ---

# 1. रिक्वेस्ट भेजना
@app.route('/send_request/<int:receiver_id>')
def send_request(receiver_id):
    if 'user_id' not in session: return redirect(url_for('login'))
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO skill_requests (sender_id, receiver_id) VALUES (%s, %s)",
                   (session['user_id'], receiver_id))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('dashboard'))


# 2. रिक्वेस्ट स्वीकार करना और मीटिंग टाइम सेट करना
@app.route('/accept_request/<int:request_id>', methods=['POST'])
def accept_request(request_id):
    if 'user_id' not in session: return redirect(url_for('login'))
    date = request.form['date']
    time = request.form['time']
    room_name = str(uuid.uuid4())  # यूनिक वीडियो कॉल रूम आईडी निर्माण

    conn = get_db_connection()
    cursor = conn.cursor()
    # रिक्वेस्ट स्टेटस अपडेट करें
    cursor.execute("UPDATE skill_requests SET status = 'accepted' WHERE id = %s", (request_id,))
    # मीटिंग शेड्यूल करें
    cursor.execute("INSERT INTO meetings (request_id, meeting_date, meeting_time, room_name) VALUES (%s, %s, %s, %s)",
                   (request_id, date, time, room_name))
    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for('dashboard'))


# 3. चैट और वीडियो कॉल पेज का रूट
@app.route('/room/<room_name>')
def room(room_name):
    if 'user_id' not in session: return redirect(url_for('login'))
    return render_template('room.html', room_name=room_name, username=session['user_name'])


# --- SocketIO चैट इवेंट्स ---
@socketio.on('message')
def handle_message(msg):
    # सभी को रूम के अंदर मैसेज भेजें
    send(msg, broadcast=True)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    # पक्का करें कि पोर्ट 5000 ही लिखा हो
    socketio.run(app, host="127.0.0.1", port=5000, debug=True, allow_unsafe_werkzeug=True)



from flask import send_from_directory
import os

@app.route('/templates/<path:filename>')
def serve_static_templates(filename):
    return send_from_directory(os.path.join(app.root_path, 'templates'), filename)

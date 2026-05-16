from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import sqlite3
import uuid
import random
from datetime import datetime, timedelta
from dateutil import tz
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

# Initialize SQLite database
conn = sqlite3.connect('syncscroll.db', check_same_thread=False)
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id TEXT PRIMARY KEY,
        username TEXT UNIQUE,
        password TEXT,
        timezone TEXT DEFAULT 'UTC'
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS sessions (
        user_id TEXT,
        session_token TEXT,
        last_active TIMESTAMP,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
''')

cursor.execute('''
    CREATE TABLE IF NOT EXISTS social_hours (
        date TEXT PRIMARY KEY,
        hour INTEGER,
        timezone TEXT
    )
''')
conn.commit()

# User class for Flask-Login
class User(UserMixin):
    def __init__(self, id, username, password, timezone):
        self.id = id
        self.username = username
        self.password = password
        self.timezone = timezone

@login_manager.user_loader
def load_user(user_id):
    cursor.execute("SELECT id, username, password, timezone FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return User(id=user[0], username=user[1], password=user[2], timezone=user[3])
    return None


def get_social_hour_for_date(date_str, timezone_str='UTC'):
    """Get or assign a random social hour for the given date."""
    cursor.execute("SELECT hour, timezone FROM social_hours WHERE date = ?", (date_str,))
    result = cursor.fetchone()
    if result:
        return result[0], result[1]
    
    # Assign a random hour (0-23)
    hour = random.randint(0, 23)
    cursor.execute("INSERT INTO social_hours (date, hour, timezone) VALUES (?, ?, ?)", (date_str, hour, timezone_str))
    conn.commit()
    return hour, timezone_str


def is_social_hour_active(timezone_str='UTC'):
    """Check if the current time is within the social hour."""
    now = datetime.now(tz.gettz(timezone_str))
    date_str = now.strftime('%Y-%m-%d')
    hour, tz_used = get_social_hour_for_date(date_str, timezone_str)
    
    start_time = datetime(now.year, now.month, now.day, hour, 0, 0, tzinfo=tz.gettz(tz_used))
    end_time = start_time + timedelta(hours=1)
    
    return start_time <= now <= end_time


def get_time_until_next_hour(timezone_str='UTC'):
    """Get the time remaining until the next social hour."""
    now = datetime.now(tz.gettz(timezone_str))
    date_str = now.strftime('%Y-%m-%d')
    hour, tz_used = get_social_hour_for_date(date_str, timezone_str)
    
    start_time = datetime(now.year, now.month, now.day, hour, 0, 0, tzinfo=tz.gettz(tz_used))
    if now < start_time:
        return start_time - now
    else:
        # Next day's hour
        next_day = now + timedelta(days=1)
        next_date_str = next_day.strftime('%Y-%m-%d')
        next_hour, _ = get_social_hour_for_date(next_date_str, timezone_str)
        next_start_time = datetime(next_day.year, next_day.month, next_day.day, next_hour, 0, 0, tzinfo=tz.gettz(tz_used))
        return next_start_time - now


@app.route('/')
def home():
    if current_user.is_authenticated:
        timezone = current_user.timezone if current_user.timezone else 'UTC'
        active = is_social_hour_active(timezone)
        time_until = get_time_until_next_hour(timezone)
        
        # Format time_until for display
        hours, remainder = divmod(time_until.seconds, 3600)
        minutes, _ = divmod(remainder, 60)
        time_until_str = f"{time_until.days}d {hours}h {minutes}m" if time_until.days > 0 else f"{hours}h {minutes}m"
        
        return render_template('dashboard.html', 
                               active=active, 
                               time_until=time_until_str,
                               timezone=timezone)
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        cursor.execute("SELECT id, username, password, timezone FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        if user and user[2] == password:
            user_obj = User(id=user[0], username=user[1], password=user[2], timezone=user[3])
            login_user(user_obj)
            return redirect(url_for('home'))
        flash('Invalid username or password')
    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        timezone = request.form.get('timezone', 'UTC')
        
        try:
            user_id = str(uuid.uuid4())
            cursor.execute("INSERT INTO users (id, username, password, timezone) VALUES (?, ?, ?, ?)", 
                           (user_id, username, password, timezone))
            conn.commit()
            flash('Registration successful! Please log in.')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username already exists')
    return render_template('register.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))


@app.route('/set_timezone', methods=['POST'])
@login_required
def set_timezone():
    timezone = request.form.get('timezone', 'UTC')
    cursor.execute("UPDATE users SET timezone = ? WHERE id = ?", (timezone, current_user.id))
    conn.commit()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
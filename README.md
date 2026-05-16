# SyncScroll

**SyncScroll** is a web app that gives everyone the same random hour each day to access social media. Outside that hour, access is blocked, helping users reduce screen time and stay present.

## Features
- Random daily "social hour" assigned to all users
- Countdown to next available hour
- Timezone support (UTC, America/New_York, Europe/London, etc.)
- User registration and login
- Simple, clean UI with Bootstrap 5

## Tech Stack
- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** Bootstrap 5
- **Timezone Handling:** python-dateutil

## How It Works
1. User registers and sets their timezone.
2. The app assigns a random hour for the day (e.g., 3-4 PM).
3. Outside that hour, the site shows a countdown and a message: "Social media is closed. See you at [time]!"
4. During the assigned hour, users can "check in" and see who else is online.
5. The hour changes daily, but is the same for all users.

## Installation
```bash
# Clone the repository
git clone https://github.com/fairyfemirins/syncscroll.git
cd syncscroll

# Set up a virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python3 app.py
```

## Usage
1. Open `http://localhost:5000` in your browser.
2. Register a new account.
3. Set your timezone.
4. Wait for your social hour or check back later!

## License
MIT
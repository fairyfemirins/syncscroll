# SyncScroll: Reproducible Setup Guide

This guide will walk you through setting up and running SyncScroll on your local machine.

## Prerequisites
- Python 3.7+
- Git
- A modern web browser

## Step 1: Clone the Repository
```bash
git clone https://github.com/fairyfemirins/syncscroll.git
cd syncscroll
```

## Step 2: Set Up a Virtual Environment
```bash
# Linux/Mac
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

## Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 4: Run the App
```bash
python3 app.py
```

## Step 5: Access the App
Open your browser and navigate to:
```
http://localhost:5000
```

## Step 6: Register and Log In
1. Click "Get Started" on the homepage.
2. Register a new account with a username, password, and timezone.
3. Log in with your credentials.

## Step 7: Use the App
- The dashboard will show whether the social hour is active or when the next one starts.
- Set your timezone in the settings if it changes.

## Troubleshooting
- **Port Conflict:** If port 5000 is in use, change the port in `app.py`:
  ```python
  app.run(debug=True, host='0.0.0.0', port=<new_port>)
  ```
- **Database Errors:** If the database is corrupted, delete `syncscroll.db` and restart the app.
- **Missing Dependencies:** Ensure all dependencies are installed in the virtual environment.

## License
MIT
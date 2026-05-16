# SyncScroll: Design Decisions & Rationale

## Problem Statement
Social media is designed to be addictive, leading to excessive screen time and reduced productivity. Users want a way to limit usage without feeling like they're missing out on important updates or social interactions.

## Solution
SyncScroll assigns all users the same random hour each day to access social media. Outside that hour, access is blocked. This creates a shared experience, reducing FOMO (Fear Of Missing Out) and encouraging users to be present.

## Design Decisions

### 1. Random Hour Assignment
- **Why?** A random hour ensures fairness and prevents users from gaming the system.
- **How?** The hour is assigned at midnight UTC and stored in the database for the day.

### 2. Timezone Support
- **Why?** Users are global, and a fixed UTC hour would be inconvenient for many.
- **How?** Users set their timezone during registration. The app uses `python-dateutil` to handle timezone conversions.

### 3. Simple UI/UX
- **Why?** The app should be intuitive and not add to the user's cognitive load.
- **How?** Bootstrap 5 is used for responsive design, and the dashboard clearly shows the countdown or active hour.

### 4. SQLite Database
- **Why?** Lightweight, serverless, and easy to set up for a small-scale app.
- **How?** The database stores user accounts, timezones, and the daily social hour.

### 5. Flask Backend
- **Why?** Flask is lightweight, easy to use, and well-suited for small web apps.
- **How?** Flask handles routing, user authentication (via Flask-Login), and database interactions.

## Challenges & Trade-offs

### 1. Scalability
- **Challenge:** SQLite is not designed for high-traffic apps.
- **Trade-off:** For the MVP, SQLite is sufficient. If the app scales, we can migrate to PostgreSQL.

### 2. User Authentication
- **Challenge:** Passwords are stored in plaintext (for simplicity).
- **Trade-off:** In a production app, passwords should be hashed (e.g., using `werkzeug.security`).

### 3. Timezone Handling
- **Challenge:** Timezone conversions can be complex.
- **Trade-off:** `python-dateutil` simplifies this, but edge cases (e.g., daylight saving time) may require additional logic.

## Future Improvements
- **Password Hashing:** Use `werkzeug.security` to hash passwords.
- **Email Verification:** Add email verification for user registration.
- **Analytics:** Track user engagement and screen time reduction.
- **Mobile App:** Build a mobile app for iOS and Android.

## License
MIT
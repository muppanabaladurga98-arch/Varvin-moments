# VARVIN MOMENTS Event Management System

A starter full-stack event management website built with Python Flask, SQLite, HTML5, CSS3, JavaScript and Tailwind CSS.

## Features
- Event categories and additional services
- Event enquiry form saved to SQLite
- AI Event Planner (rule-based starter recommendations; no external AI API)
- Live Event Preview with selectable decoration themes
- Smart Catering Calculator for vegetarian and non-vegetarian menus
- Digital Invitation Creator with print / Save as PDF

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended).
4. Install packages: `pip install -r requirements.txt`
5. Start the application: `python app.py`
6. Open `http://127.0.0.1:5000` in your browser.

SQLite database `varvin_moments.db` is created automatically.

## Important notes
- Replace the Flask `secret_key` before production deployment and use environment variables for secrets.
- The planner is rule-based, so it should be described as a smart planning assistant rather than a real generative AI integration.
- Vercel can host the Flask app, but its serverless filesystem is not a durable location for SQLite writes. For a live deployment, use a managed database (such as PostgreSQL) and configure its connection string.
- The catering quantities are rough planning estimates, not professional catering measurements.
- Add authentication and an admin dashboard before using this system with real customer data.

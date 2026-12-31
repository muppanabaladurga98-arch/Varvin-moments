from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import sqlite3
from pathlib import Path
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"
DB_PATH = Path(__file__).with_name("varvin_moments.db")

EVENTS = [
    {"name": "Wedding", "desc": "Beautiful wedding planning and decoration.", "icon": "💍"},
    {"name": "Birthday", "desc": "Memorable birthday celebrations for every age.", "icon": "🎂"},
    {"name": "Engagement", "desc": "Elegant engagement stages and floral themes.", "icon": "💐"},
    {"name": "Half Saree Function", "desc": "Traditional decor for a special occasion.", "icon": "🌸"},
    {"name": "Corporate Function", "desc": "Professional events, launches and meetings.", "icon": "🏢"},
    {"name": "Private Party", "desc": "Personalized parties with stylish arrangements.", "icon": "🎉"},
    {"name": "Catering", "desc": "Vegetarian and non-vegetarian food menus.", "icon": "🍽️"},
]
SERVICES = ["Photography", "Videography", "Flower Decoration", "Lighting", "Entertainment",
            "Bridal Styling", "Venue Arrangement"]

def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS enquiries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL, phone TEXT NOT NULL, email TEXT,
                event_type TEXT NOT NULL, event_date TEXT,
                guests INTEGER DEFAULT 0, budget REAL DEFAULT 0,
                services TEXT, message TEXT, created_at TEXT NOT NULL
            )
        """)

@app.route("/")
def home():
    return render_template("index.html", events=EVENTS, services=SERVICES)

@app.route("/enquiry", methods=["GET", "POST"])
def enquiry():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        event_type = request.form.get("event_type", "").strip()
        if not name or not phone or not event_type:
            flash("Please fill in your name, phone number and event type.", "error")
            return redirect(url_for("home") + "#contact")
        selected = ", ".join(request.form.getlist("services"))
        with connect_db() as conn:
            conn.execute("""
                INSERT INTO enquiries
                (name, phone, email, event_type, event_date, guests, budget, services, message, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (name, phone, request.form.get("email", "").strip(), event_type,
                  request.form.get("event_date", ""),
                  int(request.form.get("guests") or 0),
                  float(request.form.get("budget") or 0),
                  selected, request.form.get("message", "").strip(),
                  datetime.now().isoformat(timespec="seconds")))
        flash("Your enquiry has been submitted. VARVIN MOMENTS will contact you soon.", "success")
        return redirect(url_for("home") + "#contact")
    return redirect(url_for("home") + "#contact")

@app.route("/api/plan", methods=["POST"])
def create_plan():
    data = request.get_json(silent=True) or {}
    event = data.get("event", "Birthday")
    guests = max(1, min(int(data.get("guests", 50)), 10000))
    budget = max(0, float(data.get("budget", 0)))
    themes = {
        "Wedding": ["Royal floral theme", "Stage and mandap decoration", "Photography and videography"],
        "Birthday": ["Balloon and backdrop theme", "Cake table arrangement", "Games and entertainment"],
        "Engagement": ["Elegant floral stage", "Ring ceremony setup", "Photography"],
        "Half Saree Function": ["Traditional flower decor", "Cultural stage setup", "Photography"],
        "Corporate Function": ["Branded stage and backdrop", "Audio-visual setup", "Guest registration"],
        "Private Party": ["Customized lighting", "Music and entertainment", "Food and seating"],
        "Catering": ["Menu selection", "Guest-wise food estimate", "Serving arrangement"]
    }
    per_guest = 650 if event in ("Wedding", "Corporate Function") else 450
    estimate = guests * per_guest
    return jsonify({
        "event": event, "guests": guests, "budget": budget,
        "suggestions": themes.get(event, themes["Birthday"]),
        "estimated_catering": estimate,
        "budget_note": "Within your entered budget." if budget and estimate <= budget else
                       ("Catering estimate is above your entered budget." if budget else "Enter a budget for a comparison.")
    })

@app.route("/api/catering", methods=["POST"])
def catering():
    data = request.get_json(silent=True) or {}
    guests = max(1, min(int(data.get("guests", 1)), 10000))
    menu_type = data.get("menu_type", "veg")
    menus = {
        "veg": {"rice": 0.18, "dal": 0.10, "curry": 0.15, "roti": 2, "dessert": 1},
        "nonveg": {"rice": 0.20, "chicken": 0.18, "curry": 0.12, "roti": 2, "dessert": 1}
    }
    quantities = {item: round(amount * guests, 1) for item, amount in menus.get(menu_type, menus["veg"]).items()}
    return jsonify({"guests": guests, "menu_type": menu_type, "quantities": quantities,
                    "note": "Approximate planning quantities. Confirm final quantities with your caterer."})

@app.route("/health")
def health():
    return {"status": "ok"}

init_db()

if __name__ == "__main__":
    app.run(debug=True)

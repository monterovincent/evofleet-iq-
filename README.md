EVOFLEET IQ
Fleet Fuel Tracking & Analytics Dashboard

EVOFLEET IQ is a full-stack web application designed to help small and mid-sized fleet operators track vehicles, log fuel usage, and generate meaningful analytics from clean, validated data.

This project was built as a learning-focused system to understand backend data modeling, validation, and analytics — rather than just implementing basic CRUD functionality.

 Problem Statement

Many fleet operators still rely on:

Paper fuel logs

Excel spreadsheets

Manual odometer tracking

These approaches are error-prone and often lead to:

Incorrect fuel reports

Inconsistent odometer readings

Unreliable cost and efficiency analytics

Once bad data enters the system, all analytics become misleading.

 Solution

EVOFLEET IQ provides:

A centralized system to manage vehicles and fuel logs

Backend validation to prevent invalid data entry

Analytics dashboards that convert validated data into actionable insights

The core design principle of this project is data integrity first, analytics second.

 Key Features
Vehicle & Fuel Management

Add and manage fleet vehicles

Log fuel entries linked directly to vehicles

Backend Data Validation

Odometer readings must increase over time

Fuel volume and cost must be positive values

Invalid entries are blocked before reaching the database

Analytics & Intelligence

Total fuel consumption per vehicle

Total fuel cost per vehicle

Fuel efficiency (km per liter)

Cost per kilometer

Time-based fuel cost trends

User Experience & Safety

Interactive charts using Chart.js

Flash messages for user feedback

Safe in-app data reset (no database file deletion)

 Technical Highlights

Backend: Flask (Python)

Database: SQLite

ORM: SQLAlchemy with relational models

Templating: Jinja2

Visualization: Chart.js

Architecture: Clear separation of routes, models, templates, and static assets

Design Focus: Defensive backend logic to protect analytics accuracy

 Architecture Overview
Flask Application
│
├── Models
│   ├── Vehicle
│   └── FuelLog (linked via foreign key)
│
├── Routes
│   ├── Vehicles
│   ├── Fuel Logs
│   ├── Analytics
│   └── Trend Analysis
│
├── Templates (Jinja)
│   ├── base.html
│   ├── vehicles.html
│   ├── fuel_logs.html
│   ├── analytics.html
│   └── fuel_trends.html
│
└── SQLite Database
    └── evofleet.db

🚀 Running the Project Locally
# Activate virtual environment
.\venv\Scripts\activate

# Start the Flask server
python app.py

# Open in browser
http://127.0.0.1:5000

📚 What I Learned

How poor data quality directly impacts analytics reliability

How to enforce business rules at the backend level

How relational databases support real-world systems

How to derive analytics from validated data

How to design and implement features incrementally using clear phases

🔮 Future Improvements

User authentication and role-based access (admin vs driver)

CSV import/export for fuel logs

Vehicle selection for trend analytics

Cloud deployment

🧑‍💻 Author

Built by a Software Development student as part of a hands-on learning journey focused on real-world backend systems, data validation, and analytics.

📸 Screenshots

Section 1 — Analytics Dashboard (Lead with value)
## 📊 Fuel Analytics Dashboard

![Fuel Analytics Table](screenshots/analytics-dashboard-1.png)
![Fuel Cost Chart](screenshots/analytics-dashboard-2.png)

Section 2 — Vehicle Management

## 🚚 Vehicle Management

![Vehicle Management](screenshots/vehicle-management.png)

Section 3 — Fuel Log Tracking + Validation

## ⛽ Fuel Log Tracking & Validation

![Fuel Log Form](screenshots/fuel-log-form.png)
![Fuel Log History](screenshots/fuel-log-history.png)
![Validation Error Handling](screenshots/fuel-log-validation-error.png)


Section 4 — System Controls (Reset Safety)

## 🔐 System Control & Data Safety

![Reset Entry Point](screenshots/system-control-entry-1.png)
![Reset Confirmation](screenshots/system-reset-confirmation-2.png)
![Reset Success Feedback](screenshots/system-action-feedback-3.png)

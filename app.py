from flask import Flask, render_template, request, redirect, url_for
from models.models import db, Vehicle  
from models.models import FuelLog
from flask import Flask, render_template, request, redirect, url_for, flash


# ------------------------------------------------------------
# Create Flask app
# ------------------------------------------------------------
app = Flask(__name__)
# ------------------------------------------------------------
# Secret key (required for flash messages & sessions)
app.secret_key = "evofleet-secret-key"

# ------------------------------------------------------------
# Database Configuration
# sqlite:///evofleet.db means:
# - use SQLite
# - create / use a file named "evofleet.db" in this project folder
# ------------------------------------------------------------
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///evofleet.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ------------------------------------------------------------
# Connect SQLAlchemy db object to this Flask app
# This is like "plugging" the database system into the app
# ------------------------------------------------------------
db.init_app(app)

# ------------------------------------------------------------
# Create database tables if they do not exist yet
# This runs once when the app starts
# ------------------------------------------------------------
with app.app_context():
    db.create_all()

# ------------------------------------------------------------
# Home route
# ------------------------------------------------------------
@app.route("/")
def home():
    return render_template("base.html")


# ------------------------------------------------------------
# Vehicles Route (GET + POST)
# GET  -> show vehicle list + form
# POST -> save new vehicle from form into database
# ------------------------------------------------------------
@app.route("/vehicles", methods=["GET", "POST"])
def vehicles():
    if request.method == "POST":
        # -------------------------------
        # Read form values from HTML form
        # -------------------------------
        name = request.form.get("name")
        plate = request.form.get("plate")
        make = request.form.get("make")
        model = request.form.get("model")
        year = request.form.get("year")
        current_odometer = request.form.get("current_odometer")

        # -------------------------------
        # Create new Vehicle object
        # This is like creating a new row for the Vehicle table
        # -------------------------------
        new_vehicle = Vehicle(
            name=name,
            plate=plate,
            make=make,
            model=model,
            year=int(year) if year else None,
            current_odometer=float(current_odometer) if current_odometer else None
        )

        # -------------------------------
        # Save to database
        # db.session is like a "shopping cart" for DB changes
        # add() puts the new vehicle in the cart
        # commit() pays for it / finalizes it into the DB
        # -------------------------------
        db.session.add(new_vehicle)
        db.session.commit()

        # -------------------------------
        # Redirect prevents form resubmission on refresh
        # -------------------------------
        return redirect(url_for("vehicles"))

    # -----------------------------------
    # GET request: fetch all vehicles
    # -----------------------------------
    all_vehicles = Vehicle.query.all()

    # Render vehicles page with the list
    return render_template("vehicles.html", vehicles=all_vehicles)

# ------------------------------------------------------------
# Fuel Logs Route
# GET   show fuel log form + existing logs
# POST  save a new fuel log linked to a vehicle
# ------------------------------------------------------------
@app.route("/fuel-logs", methods=["GET", "POST"])
def fuel_logs():
    # --------------------------------------------
    # Fetch all vehicles for dropdown
    # --------------------------------------------
    vehicles = Vehicle.query.all()

    if request.method == "POST":
        # --------------------------------------------
        # Read form inputs
        # --------------------------------------------
        vehicle_id = request.form.get("vehicle_id")
        date = request.form.get("date")
        odometer = request.form.get("odometer")
        liters = request.form.get("liters")
        cost = request.form.get("cost")

        # --------------------------------------------
        # BASIC VALIDATION: required fields
        # --------------------------------------------
        if not vehicle_id or not date or not odometer or not liters or not cost:
            return "Error: All fields are required.", 400

        # --------------------------------------------
        # Convert values to numbers
        # --------------------------------------------
        odometer = float(odometer)
        liters = float(liters)
        cost = float(cost)

        # --------------------------------------------
        # RULE 1: No zero or negative values
        # --------------------------------------------
        if odometer <= 0 or liters <= 0 or cost <= 0:
            return "Error: Values must be greater than zero.", 400

        # --------------------------------------------
        # RULE 2: Odometer must increase
        # --------------------------------------------
        last_log = (
            FuelLog.query
            .filter_by(vehicle_id=vehicle_id)
            .order_by(FuelLog.odometer.desc())
            .first()
        )

        if last_log and odometer <= last_log.odometer:
            return (
                f"Error: Odometer must be greater than last reading "
                f"({last_log.odometer}).",
                400
            )

        # --------------------------------------------
        # Save valid fuel log
        # --------------------------------------------
        new_fuel_log = FuelLog(
            vehicle_id=int(vehicle_id),
            date=date,
            odometer=odometer,
            liters=liters,
            cost=cost
        )

        db.session.add(new_fuel_log)
        db.session.commit()

        # --------------------------------------------
        # Redirect to avoid duplicate submission
        # --------------------------------------------
        return redirect(url_for("fuel_logs"))

    # --------------------------------------------
    # GET request: fetch all fuel logs
    # --------------------------------------------
    fuel_logs = FuelLog.query.all()

    return render_template(
        "fuel_logs.html",
        vehicles=vehicles,
        fuel_logs=fuel_logs
    )


# ------------------------------------------------------------
# Fuel Analytics + Intelligence Route
# ------------------------------------------------------------
@app.route("/analytics")
def analytics():
    # --------------------------------------------------------
    # Fetch all vehicles
    # --------------------------------------------------------
    vehicles = Vehicle.query.all()

    # --------------------------------------------------------
    # Data for table + intelligence metrics
    # --------------------------------------------------------
    analytics_data = []

    # --------------------------------------------------------
    # Data for bar chart (Phase 6)
    # --------------------------------------------------------
    chart_labels = []
    chart_costs = []

    # --------------------------------------------------------
    # Loop through vehicles and compute intelligence
    # --------------------------------------------------------
    for vehicle in vehicles:
        fuel_logs = vehicle.fuel_logs

        # Skip vehicles with no fuel data
        if not fuel_logs:
            continue

        # ----------------------------------------------------
        # Sort fuel logs by date to ensure correct order
        # ----------------------------------------------------
        fuel_logs_sorted = sorted(
            fuel_logs,
            key=lambda log: log.date
        )

        # ----------------------------------------------------
        # Total fuel + total cost
        # ----------------------------------------------------
        total_liters = sum(log.liters for log in fuel_logs_sorted)
        total_cost = sum(log.cost for log in fuel_logs_sorted)

        # ----------------------------------------------------
        # Distance traveled (derived from odometer)
        # ----------------------------------------------------
        start_odometer = fuel_logs_sorted[0].odometer
        end_odometer = fuel_logs_sorted[-1].odometer
        distance_traveled = end_odometer - start_odometer

        # ----------------------------------------------------
        # Avoid division by zero
        # ----------------------------------------------------
        if distance_traveled > 0 and total_liters > 0:
            fuel_efficiency = distance_traveled / total_liters
            cost_per_km = total_cost / distance_traveled
        else:
            fuel_efficiency = 0
            cost_per_km = 0

        # ----------------------------------------------------
        # Store analytics + intelligence data
        # ----------------------------------------------------
        analytics_data.append({
            "vehicle_name": vehicle.name,
            "plate": vehicle.plate,
            "total_liters": round(total_liters, 2),
            "total_cost": round(total_cost, 2),
            "fuel_entries": len(fuel_logs_sorted),
            "distance_traveled": round(distance_traveled, 2),
            "fuel_efficiency": round(fuel_efficiency, 2),   # km per liter
            "cost_per_km": round(cost_per_km, 2)
        })

        # ----------------------------------------------------
        # Chart data (Phase 6 )
        # ----------------------------------------------------
        chart_labels.append(vehicle.name)
        chart_costs.append(total_cost)

    # --------------------------------------------------------
    # Render analytics template
    # --------------------------------------------------------
    return render_template(
        "analytics.html",
        analytics_data=analytics_data,
        chart_labels=chart_labels,
        chart_costs=chart_costs
    )


# ------------------------------------------------------------
# Fuel Cost Over Time (Trend Analysis)
# ------------------------------------------------------------
@app.route("/analytics/trends")
def fuel_trends():
    # --------------------------------------------------------
    # Fetch the first vehicle (simple starting point)
    # Later we can allow selecting vehicles
    # --------------------------------------------------------
    vehicle = Vehicle.query.first()

    # If no vehicles exist, return empty page
    if not vehicle:
        return render_template(
            "fuel_trends.html",
            vehicle=None,
            dates=[],
            costs=[]
        )

    # --------------------------------------------------------
    # Fetch fuel logs for this vehicle, ordered by date
    # --------------------------------------------------------
    fuel_logs = (
        FuelLog.query
        .filter_by(vehicle_id=vehicle.id)
        .order_by(FuelLog.date)
        .all()
    )

    # --------------------------------------------------------
    # Prepare lists for line chart
    # --------------------------------------------------------
    dates = []
    costs = []

    for log in fuel_logs:
        dates.append(log.date)
        costs.append(log.cost)

    # --------------------------------------------------------
    # Render trends template
    # --------------------------------------------------------
    return render_template(
        "fuel_trends.html",
        vehicle=vehicle,
        dates=dates,
        costs=costs
    )

# ------------------------------------------------------------
# RESET DATA ROUTE (Phase 8B)
# Clears all vehicle and fuel data safely
# ------------------------------------------------------------
@app.route("/reset-data", methods=["POST"])
def reset_data():
    # --------------------------------------------
    # Clear child table first
    # --------------------------------------------
    FuelLog.query.delete()

    # --------------------------------------------
    # Clear parent table
    # --------------------------------------------
    Vehicle.query.delete()

    # --------------------------------------------
    # Commit DB changes
    # --------------------------------------------
    db.session.commit()

    # --------------------------------------------
    # User feedback (Phase 8C)
    # --------------------------------------------
    flash("All fleet and fuel data has been successfully reset.")

    return redirect(url_for("home"))



# ------------------------------------------------------------
# Run server
# ------------------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)


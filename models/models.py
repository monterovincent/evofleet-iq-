from flask_sqlalchemy import SQLAlchemy

# ------------------------------------------------------------
# Create SQLAlchemy database object
# This will be connected to the Flask app in app.py
# ------------------------------------------------------------
db = SQLAlchemy()

# ------------------------------------------------------------
# Vehicle Model
# Represents one truck/vehicle in the fleet
# One Vehicle can have MANY FuelLog records
# ------------------------------------------------------------
class Vehicle(db.Model):
    # Primary key: unique ID for each vehicle
    id = db.Column(db.Integer, primary_key=True)

    # Internal name or label (e.g., "Unit 12")
    name = db.Column(db.String(120), nullable=False)

    # License plate number (must be unique)
    plate = db.Column(db.String(20), unique=True, nullable=False)

    # Manufacturer (optional)
    make = db.Column(db.String(50))

    # Model name (optional)
    model = db.Column(db.String(50))

    # Year of manufacture (optional)
    year = db.Column(db.Integer)

    # Latest odometer reading (km)
    current_odometer = db.Column(db.Float)

    # --------------------------------------------------------
    # Relationship: Vehicle → FuelLogs
    # This allows us to access:
    # vehicle.fuel_logs
    # --------------------------------------------------------
    fuel_logs = db.relationship(
        "FuelLog",
        backref="vehicle",
        lazy=True
    )


# ------------------------------------------------------------
# FuelLog Model
# Represents ONE fuel fill-up for ONE vehicle
# ------------------------------------------------------------
class FuelLog(db.Model):
    # Primary key: unique ID for each fuel log
    id = db.Column(db.Integer, primary_key=True)

    # --------------------------------------------------------
    # Foreign key linking this fuel log to a vehicle
    # vehicle.id is the parent
    # --------------------------------------------------------
    vehicle_id = db.Column(
        db.Integer,
        db.ForeignKey("vehicle.id"),
        nullable=False
    )

    # Date of fuel purchase (string for now)
    date = db.Column(db.String(20), nullable=False)

    # Odometer reading at time of fueling
    odometer = db.Column(db.Float, nullable=False)

    # Amount of fuel purchased (liters)
    liters = db.Column(db.Float, nullable=False)

    # Total cost of the fuel purchase
    cost = db.Column(db.Float, nullable=False)

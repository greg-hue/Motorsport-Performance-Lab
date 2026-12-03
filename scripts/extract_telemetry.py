
import fastf1
from pathlib import Path

# Project directories
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
CACHE_DIR = ROOT / "cache"

DATA_DIR.mkdir(exist_ok=True)
CACHE_DIR.mkdir(exist_ok=True)

# Enable FastF1 cache
fastf1.Cache.enable_cache(str(CACHE_DIR))

# Session configuration
YEAR = 2024
GRAND_PRIX = "Monza"
SESSION = "Q"
DRIVERS = ["LEC", "NOR"]

# Load session data
session = fastf1.get_session(YEAR, GRAND_PRIX, SESSION)
session.load()

# Extract telemetry for each driver
for driver in DRIVERS:

    lap = session.laps.pick_drivers(driver).pick_fastest()

    telemetry = lap.get_telemetry().add_distance()

    # Convert time to seconds
    telemetry["Time"] = telemetry["Time"].dt.total_seconds()

    # Select useful telemetry channels
    columns = [
        "Time",
        "Distance",
        "Speed",
        "RPM",
        "nGear",
        "Throttle",
        "Brake",
        "DRS",
        "X",
        "Y",
        "Z"
    ]

    telemetry = telemetry[columns].copy()

    # Convert brake status to 0 or 1
    telemetry["Brake"] = telemetry["Brake"].astype(int)

    # Export telemetry to CSV
    filename = f"{YEAR}_{GRAND_PRIX}_{SESSION}_{driver}.csv"
    telemetry.to_csv(DATA_DIR / filename, index=False)

    print(f"\nDriver: {driver}")
    print(f"Fastest lap: {lap['LapTime']}")
    print(f"Telemetry samples: {len(telemetry)}")
    print(f"File saved: {filename}")

print("\nTelemetry extraction completed.")

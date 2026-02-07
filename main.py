# main.py
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import List
import math
from datetime import datetime

# -------------------- Default bins (fix empty bins issue) --------------------
default_bins = [
    {"bin_id": "B1", "latitude": 22.57, "longitude": 88.36, "fill_level": 80},
    {"bin_id": "B2", "latitude": 22.60, "longitude": 88.40, "fill_level": 45},
    {"bin_id": "B3", "latitude": 22.55, "longitude": 88.38, "fill_level": 65}
]

# -------------------- FastAPI App --------------------
app = FastAPI(title="HaXplore'26 - ReMat & Occamy")

# -------------------- Utilities --------------------
def calculate_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    # simple Euclidean distance for demo; replace with haversine in real-world
    return math.sqrt((lat1 - lat2) ** 2 + (lon1 - lon2) ** 2)

# -------------------- Models --------------------
class Bin(BaseModel):
    bin_id: str
    latitude: float
    longitude: float
    fill_level: int  # 0-100

class Truck(BaseModel):
    truck_id: str
    latitude: float
    longitude: float
    available: bool = True

class Vendor(BaseModel):
    vendor_id: str
    name: str
    latitude: float
    longitude: float

# -------------------- In-memory 'DB' --------------------
bins_db: List[Bin] = [Bin(**b) for b in default_bins]  # fix: load default bins
trucks_db: List[Truck] = []
vendors_db: List[Vendor] = []

# -------------------- ReMat APIs (E-waste scheduling) --------------------
@app.post("/remat/add-bin")
def add_bin(b: Bin):
    if any(x.bin_id == b.bin_id for x in bins_db):
        raise HTTPException(status_code=400, detail="bin_id already exists")
    bins_db.append(b)
    return {"message": "Bin added", "bin": b}

@app.post("/remat/add-truck")
def add_truck(t: Truck):
    if any(x.truck_id == t.truck_id for x in trucks_db):
        raise HTTPException(status_code=400, detail="truck_id already exists")
    trucks_db.append(t)
    return {"message": "Truck added", "truck": t}

@app.get("/remat/list-bins")
def list_bins():
    return {"bins": bins_db}

@app.get("/remat/list-trucks")
def list_trucks():
    return {"trucks": trucks_db}

@app.get("/remat/schedule")
def schedule_pickups(threshold: int = Query(70, ge=0, le=100)):
    schedule = []
    # copy of trucks for runtime availability
    for b in bins_db:
        if b.fill_level >= threshold:
            nearest = None
            min_dist = float("inf")
            for t in trucks_db:
                if t.available:
                    d = calculate_distance(b.latitude, b.longitude, t.latitude, t.longitude)
                    if d < min_dist:
                        min_dist = d
                        nearest = t
            if nearest:
                nearest.available = False
                schedule.append({
                    "bin_id": b.bin_id,
                    "truck_id": nearest.truck_id,
                    "distance_est": round(min_dist, 6),
                    "scheduled_at": datetime.utcnow().isoformat() + "Z"
                })
    return {"total": len(schedule), "schedule": schedule}

@app.post("/remat/reset-trucks")
def reset_trucks():
    for t in trucks_db:
        t.available = True
    return {"message": "All trucks reset to available"}

# -------------------- Occamy APIs (Vendor tracking) --------------------
@app.post("/occamy/add-vendor")
def add_vendor(v: Vendor):
    if any(x.vendor_id == v.vendor_id for x in vendors_db):
        raise HTTPException(status_code=400, detail="vendor_id already exists")
    vendors_db.append(v)
    return {"message": "Vendor added", "vendor": v}

@app.get("/occamy/list-vendors")
def list_vendors():
    return {"vendors": vendors_db}

@app.get("/occamy/nearest-vendor")
def nearest_vendor(user_lat: float = Query(...), user_lon: float = Query(...)):
    if not vendors_db:
        raise HTTPException(status_code=404, detail="No vendors registered")
    nearest = None
    min_dist = float("inf")
    for v in vendors_db:
        d = calculate_distance(user_lat, user_lon, v.latitude, v.longitude)
        if d < min_dist:
            min_dist = d
            nearest = v
    return {
        "vendor_id": nearest.vendor_id,
        "vendor_name": nearest.name,
        "distance_est": round(min_dist, 6)
    }

# -------------------- Health / Info --------------------
@app.get("/")
def root():
    return {"service": "HaXplore'26 - ReMat & Occamy", "version": "1.0"}

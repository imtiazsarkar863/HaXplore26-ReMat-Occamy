# ♻️ HaXplore’26 – ReMat & Occamy Backend

A **FastAPI-based backend system** built for **HaXplore’26 Hackathon**, focusing on **smart e-waste collection (ReMat)** and **vendor discovery (Occamy)**.

This project demonstrates how bins with high fill levels are automatically scheduled for pickup using the nearest available trucks, and how users can find the nearest registered e-waste vendors.

---

## 🚀 Features

### 🔹 ReMat – Smart E-Waste Collection

* Register e-waste bins with location & fill level
* Register collection trucks
* Automatically schedule pickups for bins above a threshold
* Assign nearest available truck (distance-based)
* Reset truck availability for demo purposes

### 🔹 Occamy – Vendor Tracking

* Register e-waste vendors
* Find nearest vendor based on user location

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI
* **API Docs:** Swagger UI (OpenAPI)
* **Distance Logic:** Euclidean (demo-friendly)
* **Storage:** In-memory (no DB, hackathon optimized)

---

## 📂 Project Structure

```
HaXplore26-ReMat-Occamy/
│
├── main.py              # FastAPI application
├── requirements.txt     # Dependencies
├── .gitignore
└── README.md
```

---

## ▶️ How to Run Locally

```bash
# create virtual environment
python3 -m venv venv
source venv/bin/activate

# install dependencies
pip install -r requirements.txt

# run server
uvicorn main:app --reload
```

Open Swagger UI:
👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 🧪 Demo Flow (Recommended Order)

1. **GET** `/remat/list-bins` → view default bins
2. **POST** `/remat/add-truck` → add 1–2 trucks
3. **GET** `/remat/schedule?threshold=70` → auto pickup scheduling
4. **POST** `/remat/reset-trucks` → reset availability
5. **POST** `/occamy/add-vendor` → add vendors
6. **GET** `/occamy/nearest-vendor` → find nearest vendor

---

## 🎥 Demo Video

📹 **Google Drive Link:**
https://drive.google.com/file/d/1gRqqBPYrPItJaMmDIjWzDrIhhj93kGFU/view?usp=sharing

---

## 🧠 Design Decisions

* In-memory storage keeps the system lightweight and fast for hackathon demos
* Duplicate IDs are restricted at API level to ensure data integrity
* Simple distance logic keeps scheduling transparent and explainable to judges

---

## 🏁 Conclusion

This project demonstrates a **clean, scalable, and practical backend** for managing e-waste logistics and vendor discovery, aligned with sustainability goals.

---

**Built for HaXplore’26 Hackathon** 🚀
Team: *Solo Submission*
Developer: **Imtiaz Sarkar**

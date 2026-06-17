# 🌍 Real-Time Earthquake Data Pipeline

---

# 📌 Overview
Real-time data pipeline that fetches earthquake data from USGS API, processes it using ETL, stores it in PostgreSQL, and visualizes insights in a Streamlit dashboard.

---

# 🚀 Features
- Real-time earthquake data ingestion
- Automated ETL pipeline
- Data cleaning & transformation
- Severity classification
- PostgreSQL storage
- Interactive dashboard
- Geospatial + trend analysis
- Docker support

---

# 🏗️ Architecture
USGS API → Extract → Transform → Load → PostgreSQL → Dashboard

---

# 🧰 Tech Stack
Python | Pandas | PostgreSQL | SQLAlchemy | Streamlit | Plotly | Docker

---

# 📁 Project Structure
- ingestion/ → Data extraction
- etl/ → Data transformation
- db/ → Database handling
- dashboard/ → Streamlit app
- analytics/ → Analysis logic
- screenshots/ → Project visuals
- main.py → Pipeline runner

---

# ⚙️ ETL Pipeline
- Extract: Fetch data from USGS API  
- Transform: Clean + filter + severity tagging  
- Load: Store into PostgreSQL  

---

# 📊 Dashboard
- KPI metrics (count, avg, max, min magnitude)
- Earthquake trend analysis
- Magnitude distribution
- Geospatial map
- Raw data viewer

---

# 🗄️ Database
Table: earthquakes  
Fields: event_id, time, magnitude, place, latitude, longitude, depth, severity

---

# ▶️ Run Project
python main.py
streamlit run dashboard/app.py
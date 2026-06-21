# 🐟 AquaShield: Real-Time IoT Salmon Farm Monitoring System

## 📌 Project Overview
**AquaShield** is a enterprise-grade IoT simulation and data pipeline designed for real-time monitoring of biological metrics in aquaculture (Salmon Farming). It continuously generates, processes, and visualizes critical environmental data, ensuring an optimal and safe ecosystem.

This project demonstrates a robust hybrid cloud architecture, seamlessly integrating edge-node simulation with time-series databases and dual custom front-end visualization tools.

## 🚀 Key Features
* **Real-Time Edge Simulation:** Generates live sensor data for Temperature, pH, and Dissolved Oxygen.
* **Time-Series Data Pipeline:** High-frequency data ingestion and indexing using **InfluxDB**.
* **Dual Monitoring Cockpit:** * **Grafana:** Provides an ECG-style smooth sine-wave visualization for trend analysis.
  * **Streamlit:** A custom-built, auto-refreshing UI with metric cards and real-time data tables.
* **Automated Alert Manager:** Triggers `[CRITICAL ALERT]` logs instantly when biological anomalies are detected.
* **Containerized Ecosystem (Docker):** Fully orchestrated using **Docker & Docker-Compose** for zero-config, reproducible multi-container deployments.
* **Cloud-Ready Architecture:** Designed with isolated micro-modules (`edge_node`, `transit_node`, `ui_node`) for seamless AWS migration.

---

## 📸 End-to-End System Showcase (12-Image Gallery)

The following gallery provides a complete walkthrough of the AquaShield pipeline, from edge generation to multi-channel alerting. 

### 1. System Overview
| Feature | Visual Evidence |
| :--- | :--- |
| **Integrated Master View (Terminal + UI)** | ![Master View](screenshots/Master_View.png) |
| **System Startup Initialization** | ![Startup](screenshots/Startup.png) |

### 2. Edge Intelligence & Buffering
| Feature | Visual Evidence |
| :--- | :--- |
| **SQLite Local Database Buffering** | ![SQLite Buffer](screenshots/SQLite_buffer.png) |
| **Tabular Sensor Logs** | ![Sensor Logs](screenshots/Sensor_Logs.png) |

### 3. Cloud Synchronization
| Feature | Visual Evidence |
| :--- | :--- |
| **Cloud Sync Success Logs** | ![Sync Success](screenshots/Sync_Success.png) |
| **InfluxDB Pushed Status** | ![Data pushed to InfluxDB](screenshots/Data_Pushed_InfluxDB.png) |

### 4. Dashboards & Visualization
| Feature | Visual Evidence |
| :--- | :--- |
| **Main UI Dashboard** | ![UI Dashboard](screenshots/UI_Dashboard.png) |
| **Streamlit Recent Sensor Logs** | ![Streamlit Logs](screenshots/Streamlit_Logs.png) |
| **InfluxDB Data Explorer / Time-Series Graphs** | ![Data Explorer](screenshots/Data_Explorer.png) |
| **Grafana Analytical Panel** | ![Grafana Analytics](screenshots/Grafana_Analytics.png) |

### 5. Multi-Channel Alerting System
| Feature | Visual Evidence |
| :--- | :--- |
| **Console Critical Anomaly Alert** | ![Console Alert](screenshots/Console_Alert.png) |
| **Mobile Push Notification** | ![Mobile Alert](screenshots/Mobile_Alert.png) |
| **Automated Email Payload Detail** | ![Email Detail](screenshots/Email_Detail.png) |

---

## 🏗️ System Architecture

The pipeline follows a highly decoupled microservice-like structure:

1. **Edge Node (`simulator.py`, `main.py`):** Acts as the IoT sensor device, pushing data every few seconds.
2. **Transit Node (`local_db.py`, InfluxDB):** The central time-series data warehouse.
3. **UI Node (`dashboard.py`, Grafana & Streamlit):** Fetches real-time data using Flux queries and visualizes it instantly.

📊 Topological Flow Diagram
High-level data flow architecture (Designed in Draw.io)
### System Architecture
![Architecture Diagram](screenshots/architecture_diagram.png)

📂 Priject Structure 
AquaShield_IoT/
├── cloud_node/
│   ├── alert_manager.py         # Anomaly detection + automated email alerts
│   └── cloud_sync.py            # Pushes buffered records to InfluxDB
│
├── edge_node/
│   └── simulator.py             # Generates live sensor readings (Temp, DO, pH)
│
├── transit_node/
│   └── local_db.py              # SQLite-based local buffering layer
│
├── ui_node/
│   └── dashboard.py             # Streamlit live dashboard
│
├── screenshots/
│   ├── 🖼️architecture_diagram.png # System architecture (draw.io)
│   ├── 🖼️Console_Alert.png
│   ├── 🖼️Data_Explorer.png
│   ├── 🖼️Data_Pushed_InfluxDB.png
│   ├── 🖼️Email_Detail.png
│   ├── 🖼️Grafana_Analytics.png
│   ├── 🖼️Master_View.png
│   ├── 🖼️Mobile_Alert.png
│   ├── 🖼️Sensor_Logs.png
│   ├── 🖼️SQLite_buffer.png
│   ├── 🖼️Startup.png
│   ├── 🖼️Streamlit_Logs.png
│   ├── 🖼️Sync_Success.png
│   └── 🖼️UI_Dashboard.png
│
├── .env                          # Environment variables (DB keys, SMTP creds)
├── .gitignore
├── aquashield_local.db           # Local SQLite buffer
├── docker-compose.yml            # InfluxDB + Grafana + engine orchestration
├── main.py                       # Orchestrates Edge -> Transit -> Cloud pipeline
└── README.md

📁 Module Breakdown
Node/
Responsibility :

edge_node/
Simulates live sensor data — generates Temperature, Dissolved Oxygen & pH ticks
transit_node/
Buffers every reading locally in SQLite, guaranteeing zero data loss on network drop
cloud_node/
Syncs buffered records to InfluxDB; detects critical anomalies and dispatches email alerts
ui_node/
Streamlit dashboard for live metric cards + sensor log table
screenshots/
Visual evidence of the pipeline — logs, dashboards, alerts, and architecture diagram.

## ⚙️ Core Technical Features

* **Edge Resilience:** Local buffering mechanism via SQLite ensures continuous data logging even during prolonged network outages.
* **Automated Cloud Recovery:** Batch synchronization logic pushes buffered edge data to the cloud database the moment connectivity is restored.
* **Instant Threat Detection:** Multi-channel alerting (Console, Mobile Push, Email) notifies administrators instantly when critical biological thresholds (DO, pH, Temp) are breached.
* **Interactive Analytics:** Dual visualization engines utilizing **Streamlit** for lightweight real-time monitoring and data logging, alongside **Grafana** for deep time-series analysis.

---

## 🚀 Tech Stack

* **Languages:** Python, C/C++
* **Edge Storage:** SQLite
* **Cloud Infrastructure:** MQTT, InfluxDB
* **Visualization:** Streamlit, Grafana

---

⚙️ Getting Started (Local Setup)
Method 1: Standard Python Setup
Clone the repo and install dependencies:

Bash
git clone [https://github.com/angkonbiswas80-del/AquaShield.git](https://github.com/angkonbiswas80-del/AquaShield.git)

pip install -r requirements.txt
Run the simulation engine: python main.py

Run the Streamlit UI: streamlit run ui_node/dashboard.py

Method 2: The DevOps Way (Docker Compose) 🐳
If you have Docker installed, you can spin up the entire isolated infrastructure (InfluxDB + Grafana + Python Engine) in one single command:

Bash:

docker compose up --build -d

☁️ Future Scope (AWS Integration)
This project is architected for seamless cloud migration. The upcoming phase includes deploying the database to Amazon Timestream/InfluxDB Cloud and hosting the UI on AWS EC2/Streamlit Community Cloud for global accessibility.

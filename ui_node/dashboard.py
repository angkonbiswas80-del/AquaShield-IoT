import streamlit as st
import time
import sqlite3
import pandas as pd

# 1. Page Configuration
st.set_page_config(page_title="AquaShield IoT", page_icon="🌊", layout="wide")
st.title("🌊 AquaShield IoT Real-Time Dashboard")
st.markdown("Monitoring Salmon Farm Biological Metrics")

# 2. Function to load data from Local Transit Node
def load_data():
    # Connect to the local database (Block-2 database)
    conn = sqlite3.connect("aquashield_local.db")
    # Fetch the latest 50 records
    df = pd.read_sql_query("SELECT * FROM sensor_logs ORDER BY id DESC LIMIT 50", conn)
    conn.close()
    return df

# Load the data
df = load_data()

# 3. UI Layout & Logic
if not df.empty:
    latest_data = df.iloc[0] # Get the most recent row
    
    # --- Top Metrics Cards ---
    col1, col2, col3, col4 = st.columns(4)
    
    col1.metric(label="🌡️ Temperature", value=f"{latest_data['temperature']} °C")
    
    # Highlight DO in red if it drops below threshold
    do_value = latest_data['dissolved_oxygen']
    do_color = "🔴" if do_value < 5.0 else "💧"
    col2.metric(label=f"{do_color} Dissolved Oxygen", value=f"{do_value} mg/L")
    
    col3.metric(label="🧪 pH Level", value=f"{latest_data['ph']}")
    
    # System Status
    status = "🚨 CRITICAL WARNING" if latest_data['is_anomaly'] else "✅ STABLE"
    col4.metric(label="⚙️ System Status", value=status)
    
    st.divider()
    
    # --- Data Table ---
    st.subheader("📋 Recent Sensor Logs")
    # Display data in a nice UI table
    st.dataframe(df[['timestamp', 'temperature', 'dissolved_oxygen', 'ph', 'sync_status']], width="stretch")
    
    # Refresh Button
    if st.button("🔄 Refresh Data"):
        st.rerun()

else:
    st.warning("No data found! Please run main.py in the terminal to generate sensor data.")

time.sleep(3)
st.rerun()
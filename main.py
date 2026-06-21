import time
import sys
import os
from dotenv import load_dotenv

# Core Architecture Components
from edge_node.simulator import SalmonFarmSimulator
from transit_node.local_db import LocalDatabase
from cloud_node.cloud_sync import CloudSyncManager
from cloud_node.alert_manager import AlertManager 

# Load environment variables from .env file
load_dotenv()

# Initialize Alert Manager using .env variables
alert_mgr = AlertManager(
    sender_email=os.getenv("SENDER_EMAIL"),
    app_password=os.getenv("SENDER_PASSWORD"),
    receiver_email=os.getenv("RECEIVER_EMAIL")
)

def main():
    # Initialize core architecture components
    simulator = SalmonFarmSimulator()
    db = LocalDatabase()
    cloud = CloudSyncManager()
    
    print("=========================================================")
    print("=== AquaShield Integrated IoT Pipeline Started        ===")
    print("=== Flow: Edge -> Transit -> Cloud (Press Ctrl+C to Stop) ===")
    print("=========================================================")
    
    tick = 0
    metrics = {}  # Pre-defined to prevent UnboundLocalError during shutdown
    
    try:
        while True:
            tick += 1
            
            # Block 1: Generate real-time biological metrics
            metrics = simulator.generate_metrics()
            
            # Display streaming metrics on console terminal
            print(f"\nTick: {tick:02d} | Temp: {metrics['temperature']}°C | DO: {metrics['dissolved_oxygen']} mg/L | pH: {metrics['ph']}", end="")
            
            # Edge Intelligence: Evaluate thresholds for immediate routing alerts
            if metrics.get('is_anomaly', False):
                print(" -> ⚠️ [CRITICAL ALERT] Biological Anomaly Triggered!")
                try:
                    alert_mgr.send_warning_email(metrics, status_type="CRITICAL") 
                except Exception as e:
                    print(f" [Email Dispatch Failed: {e}]", end="")
            else:
                print(" -> [OK] Stable Environment", end="")
                
            # Block 3: Cloud Synchronization - Attempt sync every 5 ticks
            if tick % 5 == 0:
                # 'Master Key' payload: Whichever key the cloud script asks for, it's inside!
                master_payload = {
                    "temperature": metrics["temperature"],
                    "ph": metrics["ph"],
                    "dissolved_oxygen": metrics["dissolved_oxygen"],  # For scripts wanting the full name
                    "do": metrics["dissolved_oxygen"]                 # For scripts wanting the short name
                }
                
                try:
                    cloud.sync_data_to_cloud(master_payload)
                    print(" -> [✅ CLOUD SYNC SUCCESS]")
                except Exception as e:
                    print(f"\n-> [❌ CLOUD SYNC ERROR]: {e}")
            
            # Sampling interval frequency
            time.sleep(1)
            
    except KeyboardInterrupt:
        # Graceful interruption handler
        print("\n\n[INFO] Terminating AquaShield Core Processes...")
        print("[INFO] Attempting final cloud push before total shutdown...")
        
        try:
            if metrics:  # Pushes the very last recorded tick to the cloud
                final_payload = {
                    "temperature": metrics["temperature"],
                    "ph": metrics["ph"],
                    "do": metrics["dissolved_oxygen"]
                }
                cloud.sync_data_to_cloud(final_payload)
                print("[INFO] Final cloud sync successful.")
        except Exception as e:
            print(f"[WARN] Final cloud sync failed: {e}")
            
        db.close_connection()
        print("[INFO] Local Database safely disconnected. Pipeline closed.")
        sys.exit(0)

if __name__ == "__main__":
    main()
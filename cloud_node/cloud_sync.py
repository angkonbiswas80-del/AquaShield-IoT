import os
import influxdb_client
from influxdb_client.client.write_api import SYNCHRONOUS

class CloudSyncManager:
    def __init__(self):
        # Load configurations securely from the .env file
        self.url = os.getenv("INFLUXDB_URL")
        self.token = os.getenv("INFLUXDB_TOKEN")
        self.org = os.getenv("INFLUXDB_ORG")
        self.bucket = os.getenv("INFLUXDB_BUCKET")
        
        # Initialize InfluxDB Client and Synchronous Write API
        self.client = influxdb_client.InfluxDBClient(
            url=self.url, 
            token=self.token, 
            org=self.org
        )
        self.write_api = self.client.write_api(write_options=SYNCHRONOUS)
        print("[☁️ CLOUD SYNC] Connected to InfluxDB successfully.")

    def sync_data_to_cloud(self, metrics):
        # Construct a time-series data point for InfluxDB
        point = influxdb_client.Point("water_quality") \
            .field("temperature", float(metrics['temperature'])) \
            .field("dissolved_oxygen", float(metrics['dissolved_oxygen'])) \
            .field("ph", float(metrics['ph']))
        
        try:
            # Write the data point to the designated bucket
            self.write_api.write(bucket=self.bucket, org=self.org, record=point)
            print(f"[✅ CLOUD SYNC SUCCESS] Data pushed to InfluxDB -> Temp: {metrics['temperature']}°C")
        except Exception as e:
            # Graceful error handling for cloud connection issues
            print(f"[❌ CLOUD SYNC FAILED] Error: {e}")
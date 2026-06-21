import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

class AlertManager:
    def __init__(self, sender_email, app_password, receiver_email):
        self.sender = sender_email
        self.password = app_password
        self.receiver = receiver_email

    def send_warning_email(self, metrics, status_type="WARNING"):
        if status_type == "WARNING":
            subject = "⚠️ AquaShield PRE-ALERT: Metrics entering Danger Zone!"
            color = "Orange"
        else:
            subject = "🚨 AquaShield CRITICAL: Biological Anomaly Detected!"
            color = "Red"

        body = f"""
        AquaShield IoT System Alert
        -----------------------------------
        Status: {status_type}
        
        Current Sensor Readings:
        - Temperature: {metrics['temperature']} °C
        - Dissolved Oxygen: {metrics['dissolved_oxygen']} mg/L
        - pH Level: {metrics['ph']}
        
        Action Required Immediately.
        """

        msg = MIMEMultipart()
        msg['From'] = self.sender
        msg['To'] = self.receiver
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))

        try:
            # Connect to Gmail's SMTP server
            server = smtplib.SMTP('smtp.gmail.com', 587)
            server.starttls()
            server.login(self.sender, self.password)
            server.send_message(msg)
            server.quit()
            print(f"\n   [📧 EMAIL SENT] {status_type} email dispatched securely!")
        except Exception as e:
            print(f"\n   [❌ EMAIL FAILED] Could not send email. Error: {e}")
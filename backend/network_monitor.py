import random
import datetime

class NetworkMonitor:
    """
    Zaryab SecureAuth Sentinel - Network Monitoring Layer
    Simulates packet inspection and system health checks.
    """
    def __init__(self):
        self.status = "OPTIMAL"

    def get_system_metrics(self):
        """Generates mock system performance data."""
        return {
            "cpu_usage": f"{random.randint(5, 15)}%",
            "active_connections": random.randint(10, 50),
            "threat_level": "LOW",
            "last_scan": datetime.datetime.now().strftime("%H:%M:%S")
        }

    def detect_anomalies(self):
        """Simulates detection of unusual network traffic patterns."""
        # Randomly simulate a detected anomaly for demonstration
        anomalies = ["Unexpected Port 22 Traffic", "ICMP Flood", "None"]
        detected = random.choice(anomalies)
        return detected if detected != "None" else "No anomalies detected"

# Built by Zaryab
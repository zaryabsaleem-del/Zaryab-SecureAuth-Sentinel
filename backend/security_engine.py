import datetime

class SecurityEngine:
    """
    Zaryab SecureAuth Sentinel - Cybersecurity Layer
    Monitors access attempts and manages the blocklist.
    """
    def __init__(self):
        self.failed_attempts = {}  # Format: {ip: count}
        self.blocklist = set()
        self.logs = []             # NEW: Stores event dictionaries for the Dashboard
        self.MAX_ATTEMPTS = 5

    def log_attempt(self, ip_address, success):
        """Logs a login attempt and checks for brute-force patterns."""
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        if success:
            print(f"[{timestamp}] SUCCESS: Access granted to IP {ip_address}")
            self.failed_attempts[ip_address] = 0
            return True
        
        # Track failures
        count = self.failed_attempts.get(ip_address, 0) + 1
        self.failed_attempts[ip_address] = count
        
        # Determine Severity and Type for the Dashboard
        severity = "MEDIUM"
        event_type = "Failed Login Attempt"
        
        if count >= self.MAX_ATTEMPTS:
            self.blocklist.add(ip_address)
            severity = "HIGH"
            event_type = "Brute-Force Detected (IP BLOCKED)"
            print(f"[{timestamp}] CRITICAL: IP {ip_address} has been BLOCKED.")
        else:
            print(f"[{timestamp}] ALERT: Failed attempt from {ip_address} (Attempt {count})")

        # NEW: Create a structured event and add it to our logs
        event = {
            "timestamp": timestamp,
            "ip": ip_address,
            "type": event_type,
            "severity": severity
        }
        self.logs.append(event)
        
        return "BLOCKED" if count >= self.MAX_ATTEMPTS else "FAILED"

    def is_blocked(self, ip_address):
        """Checks if an IP address is currently in the blocklist."""
        return ip_address in self.blocklist

    def clear_logs(self):
        """Optional helper to reset the system logs."""
        self.logs = []
        self.failed_attempts = {}
        self.blocklist = set()
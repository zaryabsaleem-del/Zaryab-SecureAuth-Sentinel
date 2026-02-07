import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'backend')))

from auth import AuthManager
from security_engine import SecurityEngine

def run_automation():
    print("--- ZARYAB SECUREAUTH SENTINEL: AUTOMATION SUITE ---")
    auth = AuthManager()
    security = SecurityEngine()
    test_ip = "192.168.1.100"

    print(f"[TEST 1] Checking IP {test_ip} block status...")
    assert security.is_blocked(test_ip) == False
    print("RESULT: PASS")

    print("[TEST 2] Verifying credential authentication...")
    # Using the new synchronized password
    result = auth.verify_credentials("admin", "admin123")
    assert result == True
    print("RESULT: PASS")

    print("[TEST 3] Simulating brute-force attack...")
    for i in range(5):
        security.log_attempt(test_ip, success=False)
    assert security.is_blocked(test_ip) == True
    print("RESULT: PASS - IP Successfully Blocked")

    print("--------------------------------------------------")
    print("ALL AUTOMATED TESTS PASSED | Built by Zaryab")

if __name__ == "__main__":
    run_automation()
import datetime

class PathTracker:
    def __init__(self):
        # Tracks how many times each code path is executed (Decision Coverage)
        self.coverage_stats = {
            "path_valid_login": 0,
            "path_invalid_credentials": 0,
            "path_ip_blocked": 0,
            "path_session_init": 0
        }
        # Detailed history of logic execution
        self.logic_logs = []

    def record_path(self, path_id, input_data, expected_behavior):
        """Records a specific code path execution for SQA analysis."""
        self.coverage_stats[path_id] = self.coverage_stats.get(path_id, 0) + 1
        
        entry = {
            "timestamp": datetime.datetime.now().strftime("%H:%M:%S"),
            "path_id": path_id,
            "inputs": input_data,
            "expected": expected_behavior,
            "actual": "PASS" if path_id != "path_error" else "FAIL"
        }
        self.logs = self.logic_logs.insert(0, entry) # Newest at top
        self.logic_logs = self.logic_logs[:15] # Keep last 15 for UI clarity

path_tracker = PathTracker()
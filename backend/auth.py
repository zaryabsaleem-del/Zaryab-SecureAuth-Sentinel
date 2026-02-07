class AuthManager:
    def __init__(self):
        self.stored_pass = "admin123"

    def verify_credentials(self, username, password):
        # Direct comparison for debugging
        if username == "admin" and password.strip() == self.stored_pass:
            return True
        return False
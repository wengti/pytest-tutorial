class UserManager:
    def __init__(self):
        self.users = {}

    def add_user(self, username, email):
        if username in self.users:
            raise ValueError("This user already existed.")
        self.users[username] = email
        return True

    def get_user(self, username):
        if username not in self.users:
            return None
        return self.users[username]

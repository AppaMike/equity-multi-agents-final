class Memory:
    def __init__(self):
        self.sessions = {}

    def add(self, session_id, message):
        self.sessions.setdefault(session_id, []).append(message)

    def get(self, session_id):
        return self.sessions.get(session_id, [])

memory = Memory()

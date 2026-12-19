from collections import deque, defaultdict

class RateLimiter:

    def __init__(self, limit=5, window=60):
        self.limit = limit
        self.window = window
        self.requests = defaultdict(deque)

    def allow(self, user_id, now):

        user_requests = self.requests[user_id]

        # Remove requests outside the 60
        while user_requests and now - user_requests[0] >= self.window:
            user_requests.popleft()

        # Check request limit
        if len(user_requests) < self.limit:
            user_requests.append(now)
            return True

        return False

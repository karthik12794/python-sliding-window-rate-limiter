Python Sliding Window Rate Limiter

1. Project Description

This project implements a sliding window rate limiter in Python to control the number of requests made by individual users within a specified time window of 60 seconds.

2. Features

- Limits requests independently for each user.
- Uses a sliding window algorithm.
- Stores request timestamps using Python deque.
- Removes expired requests automatically.
- Allows requests within the configured limit.
- Rejects requests when the limit is exceeded.
- Handles the exact 60-second boundary correctly.

3. Algorithm

The implementation uses a dictionary with a deque for each user.

For every incoming request:

1. Identify the user's request history.
2. Remove timestamps that are 60 seconds old or older.
3. Check whether the number of remaining requests is below the limit.
4. If the limit is not reached, add the current timestamp and return True.
5. Otherwise, return False.

4. Project Structure

python-sliding-window-rate-limiter/
│
├── rate_limiter.py
├── test_rate_limiter.py
└── README.md

5. Time and Space Complexity

- Time Complexity: Amortized O(1) per request.
- Space Complexity: O(users × N), where N is the maximum number of requests allowed per user.

Each timestamp is added once and removed at most once.

6. Testing

Three test cases are included:

1. Allow requests within the configured limit.
2. Reject requests after reaching the maximum limit.
3. Allow a new request when an older request reaches the 60-second boundary.

7. Technologies Used

- Python 3
- Collections deque
- Defaultdict

8. Conclusion

The sliding window rate limiter efficiently controls user requests while maintaining low memory usage and amortized constant-time operations. It provides independent request tracking for multiple users.

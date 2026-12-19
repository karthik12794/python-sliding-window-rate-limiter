from rate_limiter import RateLimiter

# Test 1: Allow requests within the limit
def test_allow_requests():
    limiter = RateLimiter(limit=3, window=60)

    assert limiter.allow("user1", 0) == True
    assert limiter.allow("user1", 10) == True
    assert limiter.allow("user1", 20) == True

    print("Test 1 Passed")


# Test 2: Reject requests after reaching the limit
def test_reject_requests():
    limiter = RateLimiter(limit=3, window=60)

    limiter.allow("user1", 0)
    limiter.allow("user1", 10)
    limiter.allow("user1", 20)

    assert limiter.allow("user1", 30) == False

    print("Test 2 Passed")


# Test 3: Allow request at exactly 60 seconds
def test_boundary():
    limiter = RateLimiter(limit=3, window=60)

    limiter.allow("user1", 0)
    limiter.allow("user1", 10)
    limiter.allow("user1", 20)

    assert limiter.allow("user1", 60) == True

    print("Test 3 Passed")


if __name__ == "__main__":
    test_allow_requests()
    test_reject_requests()
    test_boundary()

    print("All tests passed!")

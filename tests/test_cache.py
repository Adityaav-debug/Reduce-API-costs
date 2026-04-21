import time
from app.service import generate_response

def test_cache_behavior():
    print("\n--- TEST START ---\n")

    # 1. First call → MISS
    print("\n[STEP 1] First call (MISS expected)")
    res1 = generate_response("Test prompt")

    # 2. Second call → HIT
    print("\n[STEP 2] Second call (HIT expected)")
    res2 = generate_response("Test prompt")

    assert res1 == res2

    # 3. Wait for TTL expiry
    print("\n[STEP 3] Waiting for TTL expiry...")
    time.sleep(11)

    # 4. After TTL → MISS again
    print("\n[STEP 4] After TTL (MISS expected)")
    res3 = generate_response("Test prompt")

    print("\n--- TEST COMPLETE ---\n")
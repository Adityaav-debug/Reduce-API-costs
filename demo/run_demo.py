import time
import sys
import os

# Add the project root to sys.path to allow imports from 'app'
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.service import generate_response

def run_demo():
    print("\n--- First Call (Expected: MISS) ---")
    print(generate_response("Hello world"))

    print("\n--- Second Call (Expected: HIT) ---")
    print(generate_response("Hello world"))

    print("\n--- New Prompt (Expected: MISS) ---")
    print(generate_response("Explain caching in AI"))

    print("\n--- Waiting for TTL Expiry ---")
    time.sleep(11)

    print("\n--- After TTL Expiry (Expected: MISS) ---")
    print(generate_response("Hello world"))

if __name__ == "__main__":
    run_demo()

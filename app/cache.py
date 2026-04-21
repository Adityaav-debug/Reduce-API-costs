import time
import hashlib
import json

class LLMCache:
    def __init__(self, ttl_seconds=10):
        self.cache = {}
        self.ttl = ttl_seconds

    def _generate_key(self, prompt, model, temperature, max_tokens):
        key_data = {
            "prompt": prompt,
            "model": model,
            "temperature": temperature,
            "max_tokens": max_tokens
        }
        key_string = json.dumps(key_data, sort_keys=True)
        return hashlib.md5(key_string.encode()).hexdigest()

    def get(self, prompt, model, temperature, max_tokens):
        key = self._generate_key(prompt, model, temperature, max_tokens)

        if key in self.cache:
            response, expiry = self.cache[key]

            if time.time() < expiry:
                print("[SUCCESS] CACHE HIT")
                return response
            else:
                print("[WARNING] CACHE EXPIRED")
                del self.cache[key]

        print("[ERROR] CACHE MISS")
        return None


    def set(self, prompt, model, temperature, max_tokens, response):
        key = self._generate_key(prompt, model, temperature, max_tokens)
        expiry = time.time() + self.ttl
        self.cache[key] = (response, expiry)

from app.cache import LLMCache
from app.llm import simulated_llm_api

# Initialize cache (global instance)
cache = LLMCache(ttl_seconds=10)

def generate_response(prompt, model="gpt-4", temperature=0.7, max_tokens=100):
    
    # Step 1: Check cache
    cached_response = cache.get(prompt, model, temperature, max_tokens)

    if cached_response:
        return cached_response

    # Step 2: Call LLM (cache miss)
    response = simulated_llm_api(prompt, model, temperature, max_tokens)

    # Step 3: Store in cache
    cache.set(prompt, model, temperature, max_tokens, response)

    return response

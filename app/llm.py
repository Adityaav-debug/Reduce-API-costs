import time

def simulated_llm_api(prompt, model="gpt-4", temperature=0.7, max_tokens=100):
    print("... Calling LLM API ...")
    time.sleep(3)  # simulate latency

    return f"[Model: {model}] Response for '{prompt}'"

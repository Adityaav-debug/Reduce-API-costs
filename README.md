# LLM Response Caching System

## 🚀 Overview
This project implements a caching layer for LLM responses to reduce API costs and improve latency.

---

## 🧠 Caching Strategy

### Cache Key
We generate a unique key using:
- prompt
- model
- temperature
- max_tokens

### TTL (Time-To-Live)
- Default: 10 seconds
- Ensures stale data is refreshed

---

## ⚙️ How It Works

1. User sends prompt
2. Cache is checked
3. If HIT → return cached response
4. If MISS → call LLM → store → return

---

## ▶️ Run Demo

```bash
python demo/run_demo.py
```
Impact of Caching
Cost Reduction:
Prevents repeated API calls for identical prompts → saves tokens → reduces cost
Latency Improvement:
Cached responses return instantly (milliseconds vs seconds)
Rate Limit Protection:
Fewer API calls → avoids hitting provider limits
Consistency:
Same input → same output (important for production systems)
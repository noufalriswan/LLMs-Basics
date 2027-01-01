"""
LESSON 3 - Streaming
====================
Without streaming the user stares at a blank screen until the WHOLE answer is ready.
With streaming, tokens appear as they are generated (like ChatGPT / Claude.ai).

Why it matters:
  * Much better UX (time-to-first-token feels instant).
  * Long outputs won't hit HTTP timeouts.
  * This is what you'll wire into FastAPI (StreamingResponse / SSE) + React later.

Run:  python module-01-llm-basics/03_streaming.py
"""
import sys, pathlib, time
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, print_usage

start = time.time()
first_token_at = None

with api.stream(
    model=MODEL, **EXTRA,
    max_tokens=4096,
    messages=[{
        "role": "user",
        "content": "Explain how a REST API works using a restaurant analogy, in about 150 words.",
    }],
) as stream:
    for text in stream.text_stream:
        if first_token_at is None:
            first_token_at = time.time()
        print(text, end="", flush=True)

    final = stream.get_final_message()  # the complete message, assembled for you

print(f"\n\n[time to first token: {first_token_at - start:.2f}s | total: {time.time() - start:.2f}s]")
print_usage(final)

# ---------------------------------------------------------------
# EXERCISES
#  1. Rewrite Lesson 2's chatbot to stream its replies.
#  2. CHALLENGE (uses your FastAPI skills): create a FastAPI endpoint
#     GET /chat?q=... that returns a StreamingResponse yielding the text chunks.
#     Then call it from a tiny React page and render tokens as they arrive.
# ---------------------------------------------------------------

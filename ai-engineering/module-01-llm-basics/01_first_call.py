"""
LESSON 1 - Your first LLM API call
==================================
Concepts:
  * An LLM API is just an HTTP endpoint: you send messages, you get a message back.
  * `max_tokens`   - hard cap on how long the answer can be.
  * `system`       - instructions that shape HOW the model behaves (persona, rules, format).
  * `stop_reason`  - WHY the model stopped (end_turn, max_tokens, refusal, tool_use...).
  * `usage`        - tokens in / out. Tokens = money. Always look at them.

Run:  python module-01-llm-basics/01_first_call.py
"""
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of, print_usage

response = api.create(
    model=MODEL, **EXTRA,
    max_tokens=1024,
    system="You are a pirate.",
    messages=[
        {"role": "user", "content": "what is pirates do for living?"}
    ],
)

# Always check stop_reason before trusting the content.
if response.stop_reason == "refusal":
    print("The model declined this request.")
else:
    print(text_of(response))

print_usage(response)

# ---------------------------------------------------------------
# EXERCISES (do them! change the code and re-run)
#  1. Change the system prompt to "You are a pirate." - what changes?
#  2. Set max_tokens=20. What is stop_reason now? Why does that matter in production?
#  3. Print response.model_dump_json(indent=2) to see the FULL raw response.
#  4. Ask for the answer "as a JSON list". Is it always valid JSON? (Lesson 4 fixes this.)
# ---------------------------------------------------------------

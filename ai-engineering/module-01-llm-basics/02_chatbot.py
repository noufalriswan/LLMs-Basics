"""
LESSON 2 - A chatbot with memory
================================
Key insight: the API is STATELESS. The model remembers nothing between calls.
"Memory" in a chatbot = YOU resend the whole conversation history every time.

Consequences you must understand as an AI engineer:
  * Every turn costs more (history grows -> more input tokens). Watch the counter!
  * Long chats eventually need trimming / summarizing (context management).

Run:  python module-01-llm-basics/02_chatbot.py      (type 'quit' to exit)
"""
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA

SYSTEM = "You are a helpful study buddy for a B.E. CSE student. Keep answers short."
history = []  # list of {"role": "user"|"assistant", "content": ...}

print("Chatbot ready. Type 'quit' to exit.\n")
while True:
    user_input = input("You: ").strip()
    if user_input.lower() in {"quit", "exit"}:
        break
    if not user_input:
        continue

    history.append({"role": "user", "content": user_input})

    response = api.create(
        model=MODEL, **EXTRA,
        max_tokens=2048,
        system=SYSTEM,
        messages=history,  # <-- the WHOLE conversation, every time
    )

    # Append the full content (not just text) so the history stays valid.
    history.append({"role": "assistant", "content": response.content})
    history = history[-10:]  # keep only the last 10 messages

    reply = "".join(b.text for b in response.content if b.type == "text")
    print(f"\nBot: {reply}")
    print(f"     [input tokens this turn: {response.usage.input_tokens}]\n")

# ---------------------------------------------------------------
# EXERCISES
#  1. Tell it your name, then ask "what's my name?". Now comment out the
#     history.append for the assistant - what breaks?
#  2. Notice input tokens growing each turn. Add a rule: keep only the last
#     10 messages. What does the bot forget?
#  3. Add a '/reset' command that clears history.
# ---------------------------------------------------------------

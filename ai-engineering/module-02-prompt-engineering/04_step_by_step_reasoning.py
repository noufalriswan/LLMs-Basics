"""
MODULE 2 - LESSON 4 - Let the model think step by step
======================================================
For problems with several steps (maths, logic, planning), asking the model to
reason BEFORE answering gives much better results. This is "chain of thought".

Pattern: ask for reasoning inside <thinking> tags, answer inside <answer> tags,
then your code reads ONLY the <answer> part.

(Modern models like Claude Opus also have built-in "thinking" that does this
automatically - but the prompt technique works on every model, including small ones.)

Run:  python module-02-prompt-engineering/04_step_by_step_reasoning.py
"""
import sys, pathlib, re
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of

problem = """A student has attended 36 of 50 classes. 10 more classes remain in the semester.
The college requires 75% attendance over the WHOLE semester (60 classes).
What is the maximum number of the remaining classes they can skip?"""

# ---- Direct answer: no reasoning ----
direct = api.create(
    model=MODEL, **EXTRA, max_tokens=50,
    messages=[{"role": "user", "content": problem + "\nReply with only the number."}],
)

# ---- Step by step ----
stepwise = api.create(
    model=MODEL, **EXTRA, max_tokens=1024,
    messages=[{"role": "user", "content": problem + """

First reason step by step inside <thinking> tags.
Then give only the final number inside <answer> tags."""}],
)
full = text_of(stepwise)
answer = re.search(r"<answer>(.*?)</answer>", full, re.DOTALL)

print("DIRECT ANSWER :", text_of(direct).strip())
print("\nSTEP-BY-STEP  :\n", full.strip())
print("\nEXTRACTED     :", answer.group(1).strip() if answer else "(no <answer> tag found)")
# Correct answer: needs 75% of 60 = 45 attended. Has 36, so must attend 9 of 10 -> can skip 1.

# ---------------------------------------------------------------
# EXERCISES
#  1. Run both several times. Which one is right more often?
#  2. Compare the token counts (cost!) of the two approaches.
#  3. Where would step-by-step be a WASTE? (hint: "What's the capital of India?")
# ---------------------------------------------------------------

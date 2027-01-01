"""
MODULE 2 - LESSON 1 - Be clear and specific
===========================================
The #1 rule of prompting: the model is a brilliant new employee with ZERO context.
It doesn't know your audience, format, length, or goal unless you SAY it.

A good prompt answers 5 questions:
  1. ROLE      - who should the model be?
  2. TASK      - what exactly should it do?
  3. CONTEXT   - who is it for / why?
  4. FORMAT    - what should the output look like?
  5. CONSTRAINTS - length, tone, what NOT to do

Run:  python module-02-prompt-engineering/01_clear_instructions.py
"""
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of


def ask(system: str, user: str) -> str:
    response = api.create(
        model=MODEL, **EXTRA, max_tokens=1024,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return text_of(response)


# ---- BAD prompt: vague ----
bad = ask(system="", user="Explain recursion.")

# ---- GOOD prompt: role + task + context + format + constraints ----
good = ask(
    system="You are a patient programming tutor for 2nd-year B.E. CSE students in India.",
    user="""Explain recursion.

Context: the student knows Python loops and functions but has never seen recursion.
They have a viva (oral exam) tomorrow.

Format:
1. A one-sentence definition
2. A real-life analogy
3. A short Python example (factorial) with comments
4. One common mistake to avoid

Constraints: under 150 words. Simple English. No jargon like "call stack frames".""",
)

print("=" * 60, "\nBAD PROMPT RESULT:\n", bad)
print("=" * 60, "\nGOOD PROMPT RESULT:\n", good)

# ---------------------------------------------------------------
# EXERCISES
#  1. Remove ONE part (e.g. the Format section) from the good prompt. What changes?
#  2. Change the audience to "a 10-year-old". Then to "a senior engineer".
#  3. Write a good prompt that turns your project notes into a LinkedIn post.
# ---------------------------------------------------------------

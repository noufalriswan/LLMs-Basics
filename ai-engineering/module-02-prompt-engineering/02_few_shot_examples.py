"""
MODULE 2 - LESSON 2 - Few-shot prompting (teach by example)
===========================================================
Describing what you want is good. SHOWING examples is often better.
  * zero-shot = no examples, just instructions
  * few-shot  = give 2-5 examples of input -> output, then the real input

Examples teach the model your exact format, tone and edge cases.

Run:  python module-02-prompt-engineering/02_few_shot_examples.py
"""
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of

SYSTEM = """You classify student support messages for a college helpdesk.
Reply with exactly: CATEGORY | PRIORITY
Categories: ATTENDANCE, EXAMS, FEES, HOSTEL, OTHER
Priority: HIGH, MEDIUM, LOW

<examples>
<example>
Message: My attendance shows 0% for DBMS but I attended every class!
Answer: ATTENDANCE | HIGH
</example>
<example>
Message: When will the semester exam timetable be published?
Answer: EXAMS | LOW
</example>
<example>
Message: Fee payment deadline is today and the portal is not working
Answer: FEES | HIGH
</example>
<example>
Message: Can I change my hostel room next semester?
Answer: HOSTEL | LOW
</example>
</examples>"""

test_messages = [
    "The hall ticket isn't downloading and my exam is tomorrow morning",
    "Is there a late fee if I pay the hostel fee next week?",
    "Where is the library?",
]

for msg in test_messages:
    response = api.create(
        model=MODEL, **EXTRA, max_tokens=50,
        system=SYSTEM,
        messages=[{"role": "user", "content": f"Message: {msg}\nAnswer:"}],
    )
    print(f"{msg[:55]:55} -> {text_of(response).strip()}")

# ---------------------------------------------------------------
# EXERCISES
#  1. Delete the <examples> block (zero-shot). Does the output format stay consistent?
#  2. "hostel fee" - is it FEES or HOSTEL? Add an example that decides this edge case.
#  3. Add a new category SCHOLARSHIP with one example.
# ---------------------------------------------------------------

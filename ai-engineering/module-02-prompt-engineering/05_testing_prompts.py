"""
MODULE 2 - LESSON 5 - Test your prompts (your first "eval")
===========================================================
"It worked when I tried it once" is NOT good enough.
Professionals TEST prompts on many inputs with known correct answers,
measure the score, then improve the prompt and measure again.

This is called an EVAL (evaluation). It's what separates hobby projects
from production AI systems.

Run:  python module-02-prompt-engineering/05_testing_prompts.py
"""
import sys, pathlib
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of

# Test set: input + expected answer (written by a human)
TEST_CASES = [
    ("My attendance is wrong in the portal", "ATTENDANCE"),
    ("Hall ticket not downloading", "EXAMS"),
    ("Refund for the excess fee I paid", "FEES"),
    ("The hostel wifi has been down for 3 days", "HOSTEL"),
    ("Revaluation results date?", "EXAMS"),
    ("Lost my ID card", "OTHER"),
    ("I was marked absent though I had medical leave", "ATTENDANCE"),
    ("Mess food quality is very bad", "HOSTEL"),
]

PROMPT_V1 = "Classify the message into ATTENDANCE, EXAMS, FEES, HOSTEL or OTHER."

PROMPT_V2 = """Classify a college helpdesk message into exactly one category.
ATTENDANCE: attendance records, absences, leave
EXAMS: exams, hall tickets, results, revaluation
FEES: payments, refunds, fee deadlines
HOSTEL: rooms, mess food, hostel facilities
OTHER: anything else
Reply with ONLY the category word in capitals."""


def run_eval(system_prompt: str) -> float:
    correct = 0
    for message, expected in TEST_CASES:
        response = api.create(
            model=MODEL, **EXTRA, max_tokens=20,
            system=system_prompt,
            messages=[{"role": "user", "content": message}],
        )
        got = text_of(response).strip().upper()
        ok = got == expected
        correct += ok
        print(f"  {'PASS' if ok else 'FAIL'}  {message[:45]:45} expected={expected:10} got={got}")
    score = correct / len(TEST_CASES) * 100
    print(f"  SCORE: {correct}/{len(TEST_CASES)} = {score:.0f}%\n")
    return score


print("PROMPT V1 (vague):")
v1 = run_eval(PROMPT_V1)
print("PROMPT V2 (clear definitions + strict format):")
v2 = run_eval(PROMPT_V2)
print(f"Improvement: {v1:.0f}% -> {v2:.0f}%")

# ---------------------------------------------------------------
# EXERCISES
#  1. Add 5 tricky test cases (e.g. "hostel fee refund"). Does the score drop?
#  2. Make PROMPT_V3 with few-shot examples (Lesson 2). Does it beat V2?
#  3. Run the eval 3 times. Is the score stable? Why might it change?
# ---------------------------------------------------------------

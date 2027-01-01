"""
LESSON 5 - Tool use (function calling) - the foundation of AI AGENTS
====================================================================
LLMs can't check a database, call an API, or do exact math on their own.
With tool use, YOU describe functions; the model DECIDES when to call them
and with what arguments; YOUR code runs them and sends the result back.

The loop (memorize this - every agent framework is built on it):
   1. Send messages + tool definitions
   2. If stop_reason == "tool_use"  -> run the requested tool(s)
   3. Append the results as a "tool_result" user message, go to 1
   4. If stop_reason == "end_turn"  -> done, print the answer

Run:  python module-01-llm-basics/05_tool_use.py
"""
import sys, pathlib, json
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
from config import api, MODEL, EXTRA, text_of

# ---- 1. Your real Python functions (imagine these hit a DB / API) ----
FAKE_DB = {
    "CS201": {"name": "Data Structures", "attendance": 72, "marks": 81},
    "CS202": {"name": "DBMS", "attendance": 64, "marks": 74},
    "CS203": {"name": "Operating Systems", "attendance": 88, "marks": 69},
}


def get_course_report(course_code: str) -> dict:
    return FAKE_DB.get(course_code.upper(), {"error": f"Unknown course {course_code}"})


def classes_needed(attended: int, total: int, target_percent: float) -> dict:
    """How many consecutive classes must be attended to reach target %."""
    n = 0
    while total + n == 0 or (attended + n) / (total + n) * 100 < target_percent:
        n += 1
        if n > 1000:
            return {"error": "target not reachable"}
    return {"classes_needed": n}


TOOL_FUNCTIONS = {"get_course_report": get_course_report, "classes_needed": classes_needed}

# ---- 2. Describe the tools to the model (name + description + JSON schema) ----
tools = [
    {
        "name": "get_course_report",
        "description": "Get a student's attendance % and marks for one course. Known codes: CS201, CS202, CS203.",
        "input_schema": {
            "type": "object",
            "properties": {"course_code": {"type": "string", "description": "e.g. CS201"}},
            "required": ["course_code"],
        },
    },
    {
        "name": "classes_needed",
        "description": "Exactly compute how many more consecutive classes must be attended to reach a target attendance %.",
        "input_schema": {
            "type": "object",
            "properties": {
                "attended": {"type": "integer"},
                "total": {"type": "integer"},
                "target_percent": {"type": "number"},
            },
            "required": ["attended", "total", "target_percent"],
        },
    },
]

# ---- 3. The agent loop ----
messages = [{
    "role": "user",
    "content": "Which of my courses (CS201, CS202, CS203) are below 75% attendance? "
               "For each, assume 50 classes so far and tell me how many classes I need to reach 75%.",
}]

for step in range(10):  # safety limit so a buggy loop can't run forever
    response = api.create(
        model=MODEL, max_tokens=4096, **EXTRA,
        tools=tools, messages=messages,
    )
    messages.append({"role": "assistant", "content": response.content})

    if response.stop_reason != "tool_use":
        break

    results = []
    for block in response.content:
        if block.type == "tool_use":
            print(f"  -> model calls {block.name}({json.dumps(block.input)})")
            try:
                output = TOOL_FUNCTIONS[block.name](**block.input)
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": json.dumps(output)})
            except Exception as e:  # tell the model about errors instead of crashing
                results.append({"type": "tool_result", "tool_use_id": block.id,
                                "content": str(e), "is_error": True})
    # All results go back together in ONE user message.
    messages.append({"role": "user", "content": results})

print("\nFinal answer:\n" + text_of(response))

# ---------------------------------------------------------------
# EXERCISES
#  1. Add a tool `get_timetable(day)` and ask "what's my first class on Monday?"
#  2. Replace FAKE_DB with a real SQLite DB. Add a `run_sql(query)` tool
#     (read-only!). Think: what are the SECURITY risks of letting an LLM run SQL?
#  3. Make a tool raise an error on purpose. Watch how the model reacts.
# ---------------------------------------------------------------

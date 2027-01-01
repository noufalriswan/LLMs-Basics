"""
LESSON 4 - Structured output (getting reliable JSON)
====================================================
Real apps don't want paragraphs - they want DATA to save in a DB or show in a UI.
"Please reply in JSON" works *most* of the time. "Most" isn't good enough in production.

Structured outputs: you give a schema (a Pydantic model) and the API GUARANTEES
the answer matches it. You get a validated Python object back.

Use cases: resume parsing, invoice extraction, classifying support tickets,
turning messy text into DB rows.

Run:  python module-01-llm-basics/04_structured_output.py
"""
import sys, pathlib
from typing import List, Literal
from pydantic import BaseModel
sys.path.append(str(pathlib.Path(__file__).resolve().parents[1]))
import json, re
from config import api, MODEL, EXTRA, PROVIDER, text_of


class Skill(BaseModel):
    name: str
    level: Literal["beginner", "intermediate", "advanced"]


class JobPosting(BaseModel):
    title: str
    company: str
    location: str
    remote: bool
    min_experience_years: int
    skills: List[Skill]
    salary_mentioned: bool


messy_text = """
Hiring!! Junior AI Engineer @ NeuroStack Labs (Bengaluru, hybrid - 2 days WFH).
0-1 yrs exp ok. Must know Python well, some FastAPI, basics of LLM APIs & RAG.
Bonus: React for building demos, Docker. Comp: competitive. DM to apply.
"""

if PROVIDER == "anthropic":
    # METHOD A - guaranteed: the API itself enforces the schema.
    response = api.parse(
        model=MODEL, **EXTRA,
        max_tokens=2048,
        messages=[{"role": "user", "content": f"Extract the job posting details:\n{messy_text}"}],
        output_format=JobPosting,
    )
    job = response.parsed_output  # a real, validated JobPosting object
else:
    # METHOD B - "prompt + validate": what you do when the provider (e.g. a local
    # Ollama model) can't enforce a schema. Put the schema in the prompt, then
    # VALIDATE the reply with Pydantic. If validation fails -> retry or report.
    schema = json.dumps(JobPosting.model_json_schema())
    response = api.create(
        model=MODEL, **EXTRA,
        max_tokens=2048,
        system=f"Reply with ONLY a JSON object matching this JSON schema, no other text:\n{schema}",
        messages=[{"role": "user", "content": f"Extract the job posting details:\n{messy_text}"}],
    )
    raw = text_of(response)
    match = re.search(r"\{.*\}", raw, re.DOTALL)  # small models sometimes add ```json fences
    try:
        job = JobPosting.model_validate_json(match.group(0) if match else raw)
    except Exception as e:
        sys.exit(f"Model returned invalid JSON (this is WHY Method A exists!):\n{raw}\n\n{e}")

print(job.model_dump_json(indent=2))
print(f"\nTitle: {job.title} | Remote: {job.remote} | Skills: {[s.name for s in job.skills]}")

# ---------------------------------------------------------------
# EXERCISES
#  1. Paste 3 real job posts from LinkedIn and extract them all into a list.
#  2. Save the results to a SQLite table (you know SQL!).
#  3. Build a "Resume vs Job" matcher: extract skills from both and compute the overlap.
# ---------------------------------------------------------------

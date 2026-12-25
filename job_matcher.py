import json
import ollama

MODEL_NAME = "qwen3.5:4b"


def _ask_ollama_json(prompt: str) -> dict:
    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        format="json",
        think=False,
        options={"temperature": 0},
    )
    return json.loads(response["message"]["content"])


def extract_job_requirements(jop_text: str) -> dict:
    prompt = f"""
Extract the structured requirements from the following job description.
Return ONLY valid JSON with these exact keys:
{{
  "required_skills": [],
  "experience": "",
  "education": "",
  "languages": [],
  "certifications": []
}}

Job Description:
{jop_text}
"""
    return _ask_ollama_json(prompt)


def extract_cv_info(cv_text: str) -> dict:
    prompt = f"""
Extract the structured candidate information from the following CV.
Do not invent or assume anything not present in the CV.
Return ONLY valid JSON with these exact keys:
{{
  "skills": [],
  "work_experience": [],
  "education": "",
  "languages": [],
  "certifications": []
}}

CV Text:
{cv_text}
"""
    return _ask_ollama_json(prompt)


def match_candidate(job_requirements: dict, cv_info: dict) -> dict:
    prompt = f"""
You are an expert technical recruiter. Compare the candidate's CV information against the job requirements.
Be fair and objective. Do not invent skills that are not in the candidate info.
Important: "match_score" MUST be an integer between 0 and 100 (for example: 40, NOT 0.4).
Return ONLY valid JSON with these exact keys:
{{
  "match_score": 0,
  "status": "Meets / Partially Meets / Does Not Meet",
  "matched_skills": [],
  "missing_skills": [],
  "summary": ""
}}

Job Requirements:
{json.dumps(job_requirements, indent=2)}

Candidate Info:
{json.dumps(cv_info, indent=2)}
"""
    return _ask_ollama_json(prompt)
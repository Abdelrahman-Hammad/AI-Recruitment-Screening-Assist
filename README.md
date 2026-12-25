# AI Recruitment Screening Assist

A Python CLI tool that reads job applications from Gmail, extracts text from PDF and DOCX resumes, and evaluates candidates against a job description. Resumes are evaluated by a local Ollama model.

## Features

- Searches Gmail for emails with attachments using the Gmail API.
- Downloads PDF and DOCX attachments and skips duplicates within a run.
- Extracts resume text and sends structured prompts to Ollama (qwen3.5:4b).
- Outputs JSON with a 0 to 100 match score, status, matched skills, missing skills, and a summary.
- Deletes downloaded resumes and the temp_cvs/ folder after processing.
- Includes make_cvs.py, which generates 20 sample PDF and DOCX resumes for testing.

## Tech stack

Python, Gmail API, Ollama (qwen3.5:4b), python-docx, PyPDF2

## How to run

You need Ollama running locally and your Gmail API credentials.json in the project root. These PowerShell commands set up and run the project:

powershell
ollama pull qwen3.5:4b
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
python make_cvs.py
python main.py


## Example output

json
{
  "match_score": 95,
  "status": "Meets",
  "matched_skills": [
    "Python programming",
    "Generative AI",
    "Prompt engineering",
    "LangChain",
    "LangGraph",
    "RAG systems",
    "Embeddings",
    "Vector databases"
  ],
  "missing_skills": [
    "Deep learning (not explicitly mentioned)"
  ],
  "summary": "The candidate meets all critical technical requirements..."
}


## What I learned

### New to me

- Using the Gmail API in gmail_reader.py and attachment_downloader.py to search messages, walk through nested email parts, and download attachments.
- Running a local LLM with Ollama in job_matcher.py and getting structured JSON back from it.
- Generating test data with make_cvs.py.

### Practiced and got better at

- Loops, conditionals, and sets in main.py to skip non-resume files and avoid processing duplicates.
- Handling files and paths with pathlib and shutil to save attachments and clean up temp_cvs/.

## Hardest problem

At first, qwen3.5:4b returned scores like 0.4 instead of 40, or very different scores for the same CV. I updated the prompt in job_matcher.py, set temperature: 0, and added normalize_score() in main.py to convert decimals and keep values between 0 and 100.

## Next steps

- Save results to a CSV file or database instead of only printing them.
- Add logging and retries for Gmail API rate limits and failed downloads.
import json
import shutil
from pathlib import Path

from gmail_reader import search_emails, get_message, get_header
from attachment_downloader import download_attachment
from cv_text_extractor import extract_cv_text
from job_matcher import extract_job_requirements, extract_cv_info, match_candidate


JOB_DESCRIPTION_FILE = Path("jop_test.txt")
TEMP_CVS_DIR = Path("temp_cvs")
SEARCH_QUERY = "has:attachment"
MAX_RESULTS = 5


def normalize_score(result):
    """Ensure match_score is always an integer between 0 and 100."""
    if not isinstance(result, dict):
        return result

    score = result.get("match_score")
    if isinstance(score, (int, float)):
        if 0 < score < 1:
            score = round(score * 100)
        else:
            score = round(score)
        result["match_score"] = max(0, min(100, int(score)))

    return result


def extract_attachments(payload):
    """Recursively collect attachment parts from a Gmail message payload."""
    attachments = []

    def walk(parts):
        for part in parts:
            filename = part.get("filename", "")
            body = part.get("body", {})
            attachment_id = body.get("attachmentId")

            if filename and attachment_id:
                attachments.append({
                    "filename": filename,
                    "attachmentId": attachment_id,
                })

            if "parts" in part:
                walk(part["parts"])

    if "parts" in payload:
        walk(payload["parts"])

    return attachments


def main():
    print("reading job description...")
    if not JOB_DESCRIPTION_FILE.exists():
        print(f"error: {JOB_DESCRIPTION_FILE} not found.")
        return

    job_description = JOB_DESCRIPTION_FILE.read_text(encoding="utf-8").strip()
    if not job_description:
        print("error: job description file is empty.")
        return

    job_requirements = extract_job_requirements(job_description)

    print("searching emails...")
    messages = search_emails(SEARCH_QUERY, max_results=MAX_RESULTS)
    print(f"found {len(messages)} emails\n")

    TEMP_CVS_DIR.mkdir(exist_ok=True)
    processed_files = set()

    for msg_meta in messages:
        msg_id = msg_meta["id"]
        message = get_message(msg_id)
        payload = message.get("payload", {})
        headers = payload.get("headers", [])

        sender = get_header(headers, "From")
        subject = get_header(headers, "Subject")

        print(f"from: {sender}")
        print(f"subject: {subject}")

        attachments = extract_attachments(payload)
        for att in attachments:
            filename = att["filename"]
            attachment_id = att["attachmentId"]

            if not filename.lower().endswith((".pdf", ".docx")):
                continue

            if filename in processed_files:
                print(f"skipping duplicate attachment: {filename}")
                continue

            print(f"downloading {filename}...")
            file_data = download_attachment(msg_id, attachment_id)

            if not file_data:
                print(f"failed to download: {filename}")
                continue

            file_path_obj = TEMP_CVS_DIR / filename
            if isinstance(file_data, bytes):
                file_path_obj.write_bytes(file_data)
            else:
                file_path_obj = Path(file_data)

            processed_files.add(filename)

            print("analyzing cv...")
            cv_text = extract_cv_text(file_path_obj)
            if not cv_text or not cv_text.strip():
                print(f"could not extract text from: {filename}\n")
                file_path_obj.unlink(missing_ok=True)
                continue

            cv_info = extract_cv_info(cv_text)
            result = normalize_score(match_candidate(job_requirements, cv_info))

            print(f"\nresult for {filename}:")
            print(json.dumps(result, indent=2, ensure_ascii=False))
            print()

            # Delete each CV file right after analyzing it
            file_path_obj.unlink(missing_ok=True)

    # Clean up the temp folder completely at the end of the run
    if TEMP_CVS_DIR.exists():
        shutil.rmtree(TEMP_CVS_DIR, ignore_errors=True)

    print("done")


if __name__ == "__main__":
    main()
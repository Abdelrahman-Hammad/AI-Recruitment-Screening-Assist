from pathlib import Path
from reportlab.pdfgen import canvas
from docx import Document

out_dir = Path("manual_test_cvs")
out_dir.mkdir(exist_ok=True)

candidates = [
    ("Ahmad Ali", "AI Engineer", "Python, PyTorch, TensorFlow, LangChain, LangGraph, RAG, embeddings, vector databases, NLP, Generative AI, prompt engineering, tool calling, deep learning.", "3 years as AI Engineer.", "BSc in Artificial Intelligence"),
    ("Sara Hassan", "Senior ML Engineer", "Python, PyTorch, LangChain, RAG, vector databases, deep learning, NLP, LLM orchestration.", "4 years in Machine Learning and Generative AI.", "MSc in Computer Science"),
    ("Omar Khalid", "Data Scientist", "Python, TensorFlow, scikit-learn, Pandas, SQL, NLP, embeddings.", "2 years as Data Scientist.", "BSc in Data Science"),
    ("Lina Mansour", "Junior AI Developer", "Python, PyTorch, LangChain, prompt engineering, REST APIs.", "1 year internship in Generative AI.", "BSc in Artificial Intelligence"),
    ("Yousef Nasser", "Frontend Developer", "HTML, CSS, JavaScript, React, TypeScript, Figma.", "3 years building web apps.", "BSc in Software Engineering"),
    ("Rana Saleh", "AI & NLP Engineer", "Python, NLP, PyTorch, Hugging Face, RAG, vector databases, LangGraph, prompt engineering.", "2.5 years building chatbots.", "BSc in Computer Science"),
    ("Tariq Ziad", "Backend Developer", "Java, Spring Boot, PostgreSQL, Docker, Kubernetes.", "4 years in backend development.", "BSc in Computer Engineering"),
    ("Noor Ibrahim", "MLOps & AI Engineer", "Python, PyTorch, TensorFlow, Docker, LangChain, LLM orchestration, deep learning.", "3 years deploying ML models.", "BSc in Artificial Intelligence"),
    ("Khaled Sami", "Mobile App Developer", "Flutter, Dart, Firebase, Android, iOS.", "2 years developing mobile apps.", "BSc in Computer Science"),
    ("Huda Fares", "Generative AI Specialist", "Python, Generative AI, prompt engineering, function calling, LangChain, LangGraph, RAG, vector databases, embeddings.", "2 years working on LLM agents.", "BSc in Artificial Intelligence"),
    ("Zaid Mahmoud", "QA Engineer", "Selenium, Postman, manual testing, Jira.", "3 years in software QA.", "BSc in Computer Information Systems"),
    ("Maya Adel", "Computer Vision Engineer", "Python, OpenCV, PyTorch, TensorFlow, deep learning, YOLO.", "2 years in computer vision.", "BSc in Computer Engineering"),
    ("Fadi George", "Accountant", "Excel, QuickBooks, financial reporting, auditing.", "5 years in accounting.", "BSc in Accounting"),
    ("Dina Rami", "Python Developer", "Python, FastAPI, Django, PostgreSQL, Git, basic NLP.", "2 years in Python backend.", "BSc in Computer Science"),
    ("Bilal Hasan", "Deep Learning Researcher", "Python, PyTorch, TensorFlow, deep learning, NLP, LLMs, embeddings.", "3 years AI research.", "MSc in Artificial Intelligence"),
    ("Reem Talal", "UI/UX Designer", "Figma, Adobe XD, wireframing, prototyping.", "3 years in product design.", "BSc in Graphic Design"),
    ("Samer Odeh", "AI Intern", "Python, machine learning, TensorFlow, SQL, Git.", "6 months university project in NLP.", "Final year student in AI"),
    ("Tala Karim", "NLP & RAG Engineer", "Python, NLP, RAG, vector databases, LangChain, embeddings, prompt engineering.", "2 years building RAG pipelines.", "BSc in Data Science"),
    ("Karam Nabil", "IT Support", "Windows, Linux, networking, troubleshooting, Active Directory.", "4 years in IT support.", "BSc in Information Technology"),
    ("Jana Hani", "LLM Application Engineer", "Python, LLM apps, LangGraph, LangChain, function calling, RAG, PyTorch.", "1.5 years developing AI agents.", "BSc in Artificial Intelligence"),
]


def make_pdf(path, name, title, skills, exp, edu):
    c = canvas.Canvas(str(path))
    c.setFont("Helvetica-Bold", 15)
    c.drawString(50, 780, f"CV - {name}")
    c.setFont("Helvetica", 11)
    c.drawString(50, 755, f"Role: {title}")
    c.drawString(50, 725, "Skills:")
    c.drawString(70, 705, skills[:90])
    if len(skills) > 90:
        c.drawString(70, 688, skills[90:180])
    c.drawString(50, 650, "Experience:")
    c.drawString(70, 630, exp)
    c.drawString(50, 595, "Education:")
    c.drawString(70, 575, edu)
    c.save()


def make_docx(path, name, title, skills, exp, edu):
    doc = Document()
    doc.add_heading(f"CV - {name}", level=1)
    doc.add_paragraph(f"Role: {title}")
    doc.add_paragraph(f"Skills: {skills}")
    doc.add_paragraph(f"Experience: {exp}")
    doc.add_paragraph(f"Education: {edu}")
    doc.save(str(path))


def main():
    email_lines = []

    for i, (name, title, skills, exp, edu) in enumerate(candidates, start=1):
        base_name = f"cv_{i:02d}_{name.replace(' ', '_').lower()}"

        # أول 10 PDF والـ 10 الباقيين DOCX
        if i <= 10:
            filename = f"{base_name}.pdf"
            make_pdf(out_dir / filename, name, title, skills, exp, edu)
        else:
            filename = f"{base_name}.docx"
            make_docx(out_dir / filename, name, title, skills, exp, edu)

        subject = f"Application - {name}"
        body = f"hi,\n\nattached is my cv ({name} - {title}).\n\nthanks,\n{name}"

        email_lines.append(
            f"--- Email {i} ---\n"
            f"File: {filename}\n"
            f"Subject: {subject}\n"
            f"Body:\n{body}\n"
        )
        print(f"created {i}/20: {filename}")

    (out_dir / "emails_to_send.txt").write_text("\n".join(email_lines), encoding="utf-8")
    print("\ndone! check the 'manual_test_cvs' folder.")


if __name__ == "__main__":
    main()
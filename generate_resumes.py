
from pathlib import Path
from docx import Document
import pymupdf

RESUME_DIR = Path("resumes")
RESUME_DIR.mkdir(exist_ok=True)

resumes = [
    {
        "name": "Alex Johnson",
        "role": "Python Developer",
        "email": "alex@example.com",
        "education": "B.Tech Computer Science, 2024",
        "skills": "Python, Django, Flask, SQL, Git, AWS",
        "experience": "Developed REST APIs using Django and Flask. Built automation scripts using Python.",
        "projects": "Inventory Management System, AI Chatbot"
    },
    {
        "name": "Emily Brown",
        "role": "Java Developer",
        "email": "emily@example.com",
        "education": "B.E. Information Science, 2023",
        "skills": "Java, Spring Boot, MySQL, Docker, REST APIs",
        "experience": "Built backend microservices using Spring Boot and Java.",
        "projects": "Banking Application, Employee Management System"
    },
    {
        "name": "Michael Lee",
        "role": "Data Analyst",
        "email": "michael@example.com",
        "education": "M.Sc Data Science, 2024",
        "skills": "Python, SQL, Pandas, NumPy, Power BI",
        "experience": "Performed data analysis and visualization using Python.",
        "projects": "Sales Prediction, Customer Segmentation"
    },
    {
        "name": "Sophia Wilson",
        "role": "Frontend Developer",
        "email": "sophia@example.com",
        "education": "B.Tech Computer Science, 2025",
        "skills": "HTML, CSS, JavaScript, React, TypeScript",
        "experience": "Developed responsive web applications using React.",
        "projects": "Portfolio Website, E-commerce Dashboard"
    },
    {
        "name": "Daniel Martin",
        "role": "DevOps Engineer",
        "email": "daniel@example.com",
        "education": "B.E. Computer Engineering, 2023",
        "skills": "Docker, Kubernetes, AWS, Jenkins, Linux, Python",
        "experience": "Designed CI/CD pipelines and automated deployments.",
        "projects": "Cloud Deployment Platform, Monitoring System"
    },
    {
        "name": "Olivia Taylor",
        "role": "Machine Learning Engineer",
        "email": "olivia@example.com",
        "education": "M.Tech Artificial Intelligence, 2025",
        "skills": "Python, TensorFlow, PyTorch, Scikit-learn, SQL",
        "experience": "Developed machine learning models for prediction tasks.",
        "projects": "Fraud Detection, Recommendation Engine"
    }
]

def format_resume(resume):
    return f"""
{resume['name']}
{resume['role']}

Email: {resume['email']}

EDUCATION
{resume['education']}

TECHNICAL SKILLS
{resume['skills']}

EXPERIENCE
{resume['experience']}

PROJECTS
{resume['projects']}
"""

for index, resume in enumerate(resumes):
    content = format_resume(resume).strip()

    if index < 2:
        filepath = RESUME_DIR / f"candidate_{index + 1}.txt"
        filepath.write_text(content, encoding="utf-8")

    elif index < 4:
        filepath = RESUME_DIR / f"candidate_{index + 1}.docx"
        document = Document()
        for line in content.splitlines():
            document.add_paragraph(line)
        document.save(filepath)

    else:
        filepath = RESUME_DIR / f"candidate_{index + 1}.pdf"
        pdf = pymupdf.open()
        page = pdf.new_page()
        page.insert_textbox(
            pymupdf.Rect(50, 50, 550, 780),
            content,
            fontsize=11
        )
        pdf.save(filepath)
        pdf.close()

    print(f"Created: {filepath}")

print("\nAll six additional resumes generated successfully!")


import pdfplumber
import re

from src.models import Candidate, Skill, Field


def parse_resume(pdf_path: str) -> Candidate:
    """
    Parse resume PDF into a Candidate object.
    """

    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    # Extract name
    lines = text.split("\n")
    full_name = lines[0].strip() if lines else None

    # Extract email
    email_match = re.search(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        text
    )

    email = email_match.group(0) if email_match else None

    # Extract phone
    phone_match = re.search(
        r"(\+91[- ]?)?[6-9]\d{9}",
        text
    )

    phone = phone_match.group(0) if phone_match else None

    # Extract skills
    known_skills = [
        "Python",
        "Java",
        "SQL",
        "Flask",
        "React",
        "HTML",
        "CSS",
        "JavaScript",
        "Kotlin",
        "Machine Learning",
        "Data Analysis"
    ]

    skills = []

    for skill in known_skills:
        if skill.lower() in text.lower():
            skills.append(
                Skill(
                    name=skill,
                    source="Resume PDF",
                    confidence=0.95
                )
            )

    return Candidate(
        full_name=Field(
            value=full_name,
            source="Resume PDF",
            confidence=0.95
        ) if full_name else None,

        emails=[
            Field(
                value=email,
                source="Resume PDF",
                confidence=0.95
            )
        ] if email else [],

        phones=[
            Field(
                value=phone,
                source="Resume PDF",
                confidence=0.95
            )
        ] if phone else [],

        skills=skills
    )
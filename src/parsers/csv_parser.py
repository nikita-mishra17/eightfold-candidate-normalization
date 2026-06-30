import pandas as pd

from src.models import Candidate, Skill, Field


def parse_csv(file_path: str) -> Candidate:
    """
    Parse recruiter CSV into Candidate object.
    """

    df = pd.read_csv(file_path, dtype=str)

    if df.empty:
        raise ValueError("CSV file is empty.")

    row = df.iloc[0]

    skills = []

    if pd.notna(row["skills"]):
        for skill in row["skills"].split(";"):
            skills.append(
                Skill(
                    name=skill.strip(),
                    source="Recruiter CSV",
                    confidence=0.90
                )
            )

    return Candidate(
        candidate_id=row["candidate_id"],

        full_name=Field(
            value=row["full_name"],
            source="Recruiter CSV",
            confidence=0.90
        ),

        emails=[
            Field(
                value=row["email"],
                source="Recruiter CSV",
                confidence=0.90
            )
        ],

        phones=[
            Field(
                value=row["phone"],
                source="Recruiter CSV",
                confidence=0.90
            )
        ],

        location=Field(
            value=row["location"],
            source="Recruiter CSV",
            confidence=0.90
        ),

        skills=skills
    )
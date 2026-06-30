def normalize_skill(skill: str) -> str:
    """
    Standardize skill names.
    """

    mapping = {
        "python": "Python",
        "java": "Java",
        "javascript": "JavaScript",
        "sql": "SQL",
        "html": "HTML",
        "css": "CSS",
        "flask": "Flask",
        "react": "React",
        "kotlin": "Kotlin"
    }

    return mapping.get(skill.lower().strip(), skill.title())
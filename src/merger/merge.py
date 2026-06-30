from src.models import Candidate, Field, Skill


def choose_best_field(field1: Field | None, field2: Field | None):
    """
    Return the field with the higher confidence.
    """

    if field1 is None:
        return field2

    if field2 is None:
        return field1

    if field2.confidence > field1.confidence:
        return field2

    return field1


def merge_field_list(list1, list2):
    """
    Merge email/phone fields while removing duplicates.
    """

    merged = {}

    for item in list1 + list2:
        key = item.value.lower()

        if key not in merged:
            merged[key] = item

        elif item.confidence > merged[key].confidence:
            merged[key] = item

    return list(merged.values())


def merge_skills(skills1, skills2):
    """
    Merge skills without duplicates.
    """

    merged = {}

    for skill in skills1 + skills2:
        key = skill.name.lower()

        if key not in merged:
            merged[key] = skill

        elif skill.confidence > merged[key].confidence:
            merged[key] = skill

    return list(merged.values())


def merge_candidates(csv_candidate: Candidate,
                     resume_candidate: Candidate):

    return Candidate(

        candidate_id=csv_candidate.candidate_id,

        full_name=choose_best_field(
            csv_candidate.full_name,
            resume_candidate.full_name
        ),

        emails=merge_field_list(
            csv_candidate.emails,
            resume_candidate.emails
        ),

        phones=merge_field_list(
            csv_candidate.phones,
            resume_candidate.phones
        ),

        location=choose_best_field(
            csv_candidate.location,
            resume_candidate.location
        ),

        skills=merge_skills(
            csv_candidate.skills,
            resume_candidate.skills
        )
    )
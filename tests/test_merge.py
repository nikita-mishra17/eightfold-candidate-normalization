from src.parsers.csv_parser import parse_csv
from src.parsers.pdf_parser import parse_resume

from src.merger.merge import merge_candidates


csv_candidate = parse_csv("input/recruiter.csv")

resume_candidate = parse_resume("input/resume.pdf")


merged = merge_candidates(
    csv_candidate,
    resume_candidate
)

print(merged.model_dump_json(indent=4))
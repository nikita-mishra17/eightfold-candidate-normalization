from src.parsers.csv_parser import parse_csv
from src.parsers.pdf_parser import parse_resume
from src.merger.merge import merge_candidates
from src.projector import project_candidate

import json


csv_candidate = parse_csv("input/recruiter.csv")

resume_candidate = parse_resume("input/resume.pdf")

merged = merge_candidates(
    csv_candidate,
    resume_candidate
)

result = project_candidate(
    merged,
    "config/default.json"
)

with open("output/final_candidate.json", "w") as f:
    json.dump(result, f, indent=4)

print("Candidate profile generated successfully!")
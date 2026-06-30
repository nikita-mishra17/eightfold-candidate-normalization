from src.parsers.pdf_parser import parse_resume

candidate = parse_resume("input/resume.pdf")

print(candidate.model_dump_json(indent=4))
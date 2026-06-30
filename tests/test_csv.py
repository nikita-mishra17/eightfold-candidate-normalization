from src.parsers.csv_parser import parse_csv

candidate = parse_csv("input/recruiter.csv")

print(candidate.model_dump_json(indent=4))
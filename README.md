# Eightfold Candidate Profile Normalization
> **Assignment:** Eightfold AI - Candidate Profile Normalization Pipeline  
> **Language:** Python 3.13  
> **Author:** Nikita Mishra

## Project Overview

This project implements a Candidate Profile Normalization Pipeline that combines information from multiple data sources into a single canonical candidate profile.

The system reads structured data from a Recruiter CSV and unstructured data from a Resume PDF, normalizes the extracted information, merges conflicting values using confidence scores, preserves data provenance, and generates a configurable JSON output.

---

## Features

- Parse candidate information from Recruiter CSV
- Parse candidate information from Resume PDF
- Normalize emails, phone numbers, and skills
- Merge candidate profiles from multiple sources
- Preserve confidence score and source (provenance)
- Runtime configurable output using JSON configuration
- Generate canonical candidate profile in JSON format

---

## Project Structure

```
eightfold-candidate-normalization/

├── config/
├── input/
├── output/
├── src/
│   ├── parsers/
│   ├── merger/
│   ├── normalizers/
│   ├── models.py
│   ├── projector.py
│   └── main.py
│
├── tests/
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Technologies Used

- Python 3.13
- Pandas
- Pydantic
- pdfplumber
- phonenumbers
- RapidFuzz
- pytest

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create Virtual Environment

```bash
python -m venv venv
```

Activate Virtual Environment

Windows

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

Execute

```bash
python -m src.main
```

The final candidate profile will be generated inside

```
output/final_candidate.json
```

---

## Running Tests

```bash
python -m tests.test_model
python -m tests.test_csv
python -m tests.test_pdf
python -m tests.test_normalizers
python -m tests.test_merge
```

---

## Sample Workflow

```
Recruiter CSV
        │
        ▼
CSV Parser
        │
        ▼
Resume PDF
        │
        ▼
PDF Parser
        │
        ▼
Normalization
        │
        ▼
Merge Engine
        │
        ▼
Projector
        │
        ▼
Final Candidate JSON
```

---

## Assumptions

- Resume contains extractable text.
- CSV follows the expected column format.
- Resume information is considered slightly more reliable than recruiter CSV for conflicting fields.
- Confidence values are assigned based on source reliability.

---
# Sample Input

### Recruiter CSV

```csv
candidate_id,full_name,email,phone,location,skills
1001,Nikita Mishra,nikita.mishra@gmail.com,+919876543210,Pune,"Python;Java;SQL;Machine Learning;Data Analysis"
```

### Resume PDF

The resume PDF contains information such as:

- Candidate Name
- Email Address
- Phone Number
- Skills
- Education
- Work Experience

The application extracts the required information automatically using the PDF parser.

---

# Sample Output

Example of the generated canonical profile:

```json
{
    "candidate_id": "1001",
    "full_name": {
        "value": "Nikita Mishra",
        "source": "Resume PDF",
        "confidence": 0.95
    },
    "emails": [
        {
            "value": "nikita.mishra@gmail.com",
            "source": "Recruiter CSV",
            "confidence": 0.90
        },
        {
            "value": "mishniki1704@gmail.com",
            "source": "Resume PDF",
            "confidence": 0.95
        }
    ],
    "phones": [
        {
            "value": "+917735612546",
            "source": "Resume PDF",
            "confidence": 0.95
        }
    ],
    "skills": [
        {
            "name": "Python",
            "source": "Resume PDF",
            "confidence": 0.95
        },
        {
            "name": "Java",
            "source": "Recruiter CSV",
            "confidence": 0.90
        },
        {
            "name": "SQL",
            "source": "Resume PDF",
            "confidence": 0.95
        }
    ]
}
```

---

# Design Decisions

During implementation, the following design choices were made:

- A common `Candidate` model is used across all data sources.
- Parsing, normalization, and merging are implemented as separate modules to keep the code modular and maintainable.
- Every extracted field stores both its **confidence score** and **source (provenance)** to support conflict resolution and explainability.
- Output generation is configuration-driven using JSON, allowing different output schemas without modifying the source code.
- The project is structured to make it easy to add additional sources such as LinkedIn profiles or ATS exports in the future.
---

## Future Improvements

- LinkedIn profile parsing
- ATS JSON integration
- Dynamic confidence calculation
- Better skill extraction using NLP
- REST API support

---

## Author

Nikita Mishra
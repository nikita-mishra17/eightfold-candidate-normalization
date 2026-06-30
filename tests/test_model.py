from src.models import Candidate, Field

candidate = Candidate(
    candidate_id="001",

    full_name=Field(
        value="Nikita Mishra",
        source="Manual Test",
        confidence=1.0
    ),

    emails=[
        Field(
            value="nikita@gmail.com",
            source="Manual Test",
            confidence=1.0
        )
    ],

    phones=[
        Field(
            value="+919876543210",
            source="Manual Test",
            confidence=1.0
        )
    ]
)

print(candidate.model_dump_json(indent=4))
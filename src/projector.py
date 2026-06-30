import json
from pydantic import BaseModel


def project_candidate(candidate, config_path):
    """
    Generate output JSON based on runtime config.
    """

    with open(config_path, "r") as f:
        config = json.load(f)

    output = {}

    for field in config.get("fields", []):
        value = getattr(candidate, field, None)

        if value is None:
            continue

        # Convert Pydantic models to dictionaries
        if isinstance(value, BaseModel):
            output[field] = value.model_dump()

        elif isinstance(value, list):
            output[field] = [
                item.model_dump() if isinstance(item, BaseModel) else item
                for item in value
            ]

        else:
            output[field] = value

    return output
import json

def parse_json(json_string: str) -> dict:
    try:
        return json.loads(json_string)
    except json.JSONDecodeError:
        raise ValueError("Invalid JSON input")

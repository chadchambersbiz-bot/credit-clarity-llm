import json

def validate_output(raw_output):
    try:
        parsed = json.loads(raw_output)
        required_keys = [
            "explanation",
            "referenced_policies",
            "confidence_score"
        ]

        for key in required_keys:
            if key not in parsed:
                return False, "Missing required field"

        if not isinstance(parsed["referenced_policies"], list):
            return False, "referenced_policies must be list"

        return True, parsed

    except Exception:
        return False, "Invalid JSON format"
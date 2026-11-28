"""Check shipped fixtures, content digests, payload schema and semantic cases.

Run from any directory with Python 3 and jsonschema 4 installed.
"""
import hashlib
import json
import sys
from pathlib import Path
try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit("Install the checker dependency with: python -m pip install 'jsonschema>=4.18,<5'")

ROOT = Path(__file__).resolve().parents[1]


def read_json(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


def valid_geometry(shape):
    kind = shape["type"]
    epsilon = 1e-9
    if kind == "rectangle":
        return (shape["x"] + shape["width"] <= 1 + epsilon and
                shape["y"] + shape["height"] <= 1 + epsilon)
    if kind == "ellipse":
        for axis in ["X", "Y"]:
            center = shape["center" + axis]
            radius = shape["radius" + axis]
            if center - radius < -epsilon or center + radius > 1 + epsilon:
                return False
        return True
    if kind in {"arrow", "line"}:
        return shape["from"] != shape["to"]
    return any(point != shape["points"][0] for point in shape["points"])


def classify(body, validator, duration):
    if not validator.is_valid(body):
        return "schema_reject"
    timestamp = body["timestampMs"]
    shapes = body["annotation"]["shapes"]
    unique_ids = {shape["id"].lower() for shape in shapes}
    if (timestamp is not None and timestamp > duration or
            len(unique_ids) != len(shapes) or
            not all(valid_geometry(shape) for shape in shapes)):
        return "semantic_reject"
    return "accept"


def main():
    schema = read_json("contracts/feedback.schema.json")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    suite = read_json("fixtures/feedback-cases.json")
    errors = []
    for case in suite["cases"]:
        actual = classify(case["body"], validator, suite["durationMs"])
        if actual != case["result"]:
            errors.append(f"{case['name']} expected {case['result']}, received {actual}")
    media = read_json("fixtures/media.json")
    for clip in media:
        actual = hashlib.sha256((ROOT / "fixtures" / clip["file"]).read_bytes()).hexdigest()
        if actual != clip["sha256"]:
            errors.append(f"File digest mismatch in {clip['file']}")
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(suite['cases'])} feedback cases and {len(media)} video digests passed.")


if __name__ == "__main__":
    main()

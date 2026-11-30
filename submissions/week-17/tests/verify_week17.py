from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[3]
spec_text = (root / "docs/openapi.yaml").read_text(encoding="utf-8")
routes = (root / "backend/routes/api.php").read_text(encoding="utf-8")
expected = []
for method, path in re.findall(r"Route::(get|post|patch)\('([^']+)'", routes):
    normalized = path if path.startswith("/") else "/" + path
    expected.append((method, re.sub(r"\{[^}]+\}", "{id}", normalized)))
missing = []
for method, path in expected:
    path_match = re.search(
        rf"(?ms)^  {re.escape(path)}:\s*\n(?P<body>.*?)(?=^  /|^components:)",
        spec_text,
    )
    if not path_match or not re.search(rf"(?m)^    {method}:", path_match.group("body")):
        missing.append((method, path))
required = [
    "submissions/week-17/tests/uat-plan.md",
    "submissions/week-17/tests/uat-session-record.md",
    "submissions/week-17/reports/evaluation-matrix.md",
    "submissions/week-17/reports/architecture-decision-record.md",
    "docs/week-17-handover.md",
]
absent = [p for p in required if not (root / p).is_file()]
print(f"OpenAPI operations expected: {len(expected)}")
print(f"Missing operations: {missing}")
print(f"Missing required files: {absent}")
if missing or absent:
    sys.exit(1)
print("Week 17 documentation contract verification passed.")

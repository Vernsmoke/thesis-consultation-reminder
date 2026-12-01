from __future__ import annotations

import importlib.util
from pathlib import Path
import shutil

from docx import Document
from docx.shared import Inches, Pt


ROOT = Path(__file__).resolve().parents[3]
REPORTS = ROOT / "submissions" / "week-17" / "reports"
FILES = [
    "activity-1-uat-acceptance.md",
    "architecture-decision-record.md",
    "evaluation-matrix.md",
    "SA9-integration-solution-evaluation.md",
    "AS3-advanced-technical-solution.md",
    "reflection-preparation.md",
]
UAT_FILES = [
    ROOT / "submissions" / "week-17" / "tests" / "uat-plan.md",
    ROOT / "submissions" / "week-17" / "tests" / "uat-session-record.md",
]

spec = importlib.util.spec_from_file_location(
    "week15_builder", ROOT / "submissions" / "week-15" / "tests" / "build-reports.py"
)
builder = importlib.util.module_from_spec(spec)
assert spec.loader
spec.loader.exec_module(builder)


def build(source: Path) -> Path:
    output = builder.build(source)
    document = Document(output)
    document.sections[0].header.paragraphs[0].text = "PFEBSIT 002   PROJECT 29   WEEK 17"
    properties = document.core_properties
    properties.subject = "PFEBSIT 002 Project 29 Week 17"
    properties.keywords = "Week 17, UAT, SA9, AS3, architecture, handover"
    properties.comments = "Prepared from verified project evidence; student acceptance is recorded separately from institutional approval."
    if source.name == "reflection-preparation.md":
        for section in document.sections:
            for paragraph in section.footer.paragraphs:
                if "REFLECTION PREPARATION" in paragraph.text:
                    for run in paragraph.runs:
                        if "REFLECTION PREPARATION" in run.text:
                            run.text = run.text.replace("REFLECTION PREPARATION", "FINAL REFLECTION")
    if source.name in {"evaluation-matrix.md", "SA9-integration-solution-evaluation.md"}:
        document.styles["Normal"].font.size = Pt(10)
        for section in document.sections:
            section.top_margin = Inches(0.55)
            section.bottom_margin = Inches(0.55)
    if source.name == "SA9-integration-solution-evaluation.md":
        document.styles["Normal"].font.size = Pt(9.5)
        for section in document.sections:
            section.top_margin = Inches(0.45)
            section.bottom_margin = Inches(0.45)
    document.save(output)
    if source.parent != REPORTS:
        destination = REPORTS / output.name
        shutil.copy2(output, destination)
        output.unlink()
        output = destination
    return output


if __name__ == "__main__":
    for item in FILES:
        print(build(REPORTS / item))
    for item in UAT_FILES:
        print(build(item))

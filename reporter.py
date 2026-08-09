from pathlib import Path
from typing import Dict, List
import json

from retriever import Evidence


def compile_report(
    topic: str,
    subquestions: List[str],
    answers: Dict[str, str],
    evidence_map: Dict[str, List[Evidence]]
) -> str:
    lines = [f"# Research Report: {topic}", ""]

    for question in subquestions:
        lines.append(f"## {question}")
        lines.append(answers.get(question, ""))
        lines.append("")

    reference_files = []
    seen = set()

    for evidences in evidence_map.values():
        for e in evidences:
            if e.file not in seen:
                seen.add(e.file)
                reference_files.append(e.file)

    lines.append("## References")
    if reference_files:
        for ref in reference_files:
            lines.append(f"- {ref}")
    else:
        lines.append("- No references retrieved.")

    lines.append("")
    return "\n".join(lines).strip() + "\n"


def save_report(report: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "final_report.md"
    path.write_text(report, encoding="utf-8")
    return path


def save_evidence(evidence_map: Dict[str, List[Evidence]], output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "evidence.json"

    serializable = {
        question: [e.__dict__ for e in evidences]
        for question, evidences in evidence_map.items()
    }

    path.write_text(json.dumps(serializable, indent=2), encoding="utf-8")
    return path
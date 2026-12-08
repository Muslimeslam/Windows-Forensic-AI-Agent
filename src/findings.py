
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
FINDINGS_FILE = BASE_DIR / "output" / "findings.json"


def load_findings():
    """Load existing forensic findings."""
    if not FINDINGS_FILE.exists():
        return []

    with FINDINGS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_finding(
    title,
    description,
    source_file,
    source_row,
    confidence="Medium"
):
    """Save a finding with its evidence source and record."""

    findings = load_findings()

    finding = {
        "id": len(findings) + 1,
        "title": title,
        "description": description,
        "source_file": str(source_file),
        "source_row": source_row,
        "confidence": confidence,
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    findings.append(finding)

    FINDINGS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with FINDINGS_FILE.open("w", encoding="utf-8") as file:
        json.dump(findings, file, indent=4, ensure_ascii=False)

    return finding


def get_findings():
    """Return all saved findings."""
    return load_findings()

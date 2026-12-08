
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai

if __package__:
    from .forensic_tools import run_pecmd, run_mftecmd, run_recmd
    from .findings import save_finding, get_findings
else:
    from forensic_tools import run_pecmd, run_mftecmd, run_recmd
    from findings import save_finding, get_findings


# ============================================================
# PROJECT CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "working"
OUTPUT_DIR = BASE_DIR / "output"
SKILLS_DIR = BASE_DIR / "skills"

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)


# ============================================================
# SKILL LOADER
# ============================================================

def load_skills():
    """Load all four forensic skill playbooks."""

    skill_names = [
        "evidence-safety",
        "program-execution",
        "persistence-and-usb",
        "report-writing"
    ]

    skills = {}

    for name in skill_names:
        skill_file = SKILLS_DIR / name / "SKILL.md"

        if not skill_file.exists():
            raise FileNotFoundError(
                f"Required skill not found: {skill_file}"
            )

        skills[name] = skill_file.read_text(
            encoding="utf-8"
        )

    return skills


# ============================================================
# EVIDENCE COLLECTION
# ============================================================

def collect_evidence():
    """Run forensic tools and collect at most 20 rows per tool."""

    print("Running PECmd...")

    prefetch = run_pecmd(
        DATA_DIR / "prefetch"
    )

    print("Running MFTECmd...")

    mft = run_mftecmd(
        DATA_DIR / "mft" / "MFT"
    )

    print("Running RECmd...")

    registry = run_recmd(
        DATA_DIR / "registry" / "NTUSER-WIN10.DAT"
    )

    evidence = {
        "prefetch": {
            "returncode": prefetch["returncode"],
            "rows": prefetch.get("rows", [])[:20]
        },

        "mft": {
            "returncode": mft["returncode"],
            "rows": mft.get("rows", [])[:20]
        },

        "registry": {
            "returncode": registry["returncode"],
            "rows": registry.get("rows", [])[:20]
        }
    }

    return evidence


# ============================================================
# AI AGENT
# ============================================================

def ask_agent(question, evidence=None):
    """Ask Gemini using forensic evidence and all four skills."""

    if evidence is None:
        evidence = {}

    skills = load_skills()

    skill_context = "\n\n".join(
        f"SKILL: {name}\n{content}"
        for name, content in skills.items()
    )

    prompt = f"""
You are a careful Windows digital forensics assistant.

Follow the four forensic skill playbooks below.

FORENSIC SKILLS:
{skill_context}

INVESTIGATION RULES:
- Analyze only the supplied evidence.
- Never invent findings, timestamps, or file paths.
- Distinguish observations from interpretations.
- Explain limitations and uncertainty.
- Do not claim a registry search hit proves execution.
- Do not claim Prefetch proves successful application operation.
- MFT metadata alone does not prove program execution.
- These sample artifacts may originate from different systems.
- Never combine artifacts into one host timeline without proof.
- Cite evidence filenames and relevant rows when available.
- Do not claim user attribution without supporting evidence.
- Follow the evidence-safety instructions.
- Keep answers clear and suitable for forensic reporting.

EVIDENCE:
{json.dumps(evidence, ensure_ascii=False, default=str)}

QUESTION:
{question}

Provide an evidence-based answer.
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "temperature": 0.2,
            "max_output_tokens": 2048
        }
    )

    return response.text


# ============================================================
# SAVE FINDING
# ============================================================

def save_finding_interactive():
    """Collect finding details and save them to findings.json."""

    print("\n=== SAVE FORENSIC FINDING ===")

    title = input("Finding title: ").strip()

    if not title:
        print("A finding title is required.")
        return

    description = input("Finding description: ").strip()

    if not description:
        print("A finding description is required.")
        return

    source_file = input("Evidence source file: ").strip()

    if not source_file:
        print("An evidence source file is required.")
        return

    source_row = input("Relevant row or record: ").strip()

    if not source_row:
        print("A source row or record is required.")
        return

    confidence = input(
        "Confidence (High/Medium/Low): "
    ).strip().capitalize()

    if confidence not in ["High", "Medium", "Low"]:
        confidence = "Medium"

    finding = save_finding(
        title=title,
        description=description,
        source_file=source_file,
        source_row=source_row,
        confidence=confidence
    )

    print("\nFinding saved successfully!")
    print("Finding ID:", finding["id"])
    print("Saved to:", OUTPUT_DIR / "findings.json")


# ============================================================
# REPORT GENERATION
# ============================================================

def generate_report():
    """Generate a Markdown forensic report from saved findings."""

    findings = get_findings()
    skills = load_skills()

    if not findings:
        print("No saved findings are available.")
        return None

    skill_context = "\n\n".join(
        f"SKILL: {name}\n{content}"
        for name, content in skills.items()
    )

    prompt = f"""
Write a professional Windows digital forensic report in Markdown.

Follow the report-writing and evidence-safety playbooks.

SKILL INSTRUCTIONS:
{skill_context}

REPORT REQUIREMENTS:
1. Executive Summary
2. Investigation Scope
3. Evidence Sources
4. Tools and Methods
5. Findings
6. Timeline, only if supported
7. Limitations and Uncertainty
8. Conclusion

IMPORTANT RULES:
- Use only the saved findings below.
- Include every genuine saved finding.
- Include the source file and relevant source row for every finding.
- Include confidence levels.
- Separate observations from interpretations.
- Never invent evidence or timestamps.
- Do not claim attribution without evidence.
- Do not combine potentially different systems into one timeline.
- Clearly identify test data if any is present.
- Do not overstate forensic conclusions.

SAVED FINDINGS:
{json.dumps(findings, ensure_ascii=False, indent=2)}
"""

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={
            "temperature": 0.2,
            "max_output_tokens": 4096
        }
    )

    report = response.text

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    report_path = OUTPUT_DIR / "report.md"

    report_path.write_text(
        report,
        encoding="utf-8"
    )

    print("\nReport generated successfully!")
    print("Report location:", report_path)

    return report_path


# ============================================================
# MAIN APPLICATION
# ============================================================

def main():

    print("\n======================================")
    print("     WINDOWS DFIR AI ASSISTANT")
    print("======================================")

    try:
        skills = load_skills()
        print(f"\nLoaded {len(skills)} forensic skills.")

        evidence = collect_evidence()

    except Exception as error:
        print("\nInitialization error:", error)
        return

    print("\nEvidence collection completed.")

    print("\nAvailable commands:")
    print("- Ask any forensic question")
    print("- save   : Save a forensic finding")
    print("- report : Generate report.md")
    print("- exit   : Exit the application")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() == "exit":
            print("Exiting forensic assistant.")
            break

        elif question.lower() == "save":
            try:
                save_finding_interactive()
            except Exception as error:
                print("Finding save error:", error)

            continue

        elif question.lower() == "report":
            try:
                generate_report()
            except Exception as error:
                print("Report generation error:", error)

            continue

        elif not question:
            continue

        try:
            answer = ask_agent(
                question,
                evidence
            )

            print("\nAI:\n", answer)

        except Exception as error:
            print("\nAI error:", error)


if __name__ == "__main__":
    main()

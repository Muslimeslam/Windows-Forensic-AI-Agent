# Windows Forensic AI Agent

<p align="center">
  <strong>An AI-powered Windows Digital Forensics and Incident Response (DFIR) assistant</strong>
</p>

<p align="center">
  Python · Gemini AI · Eric Zimmerman Tools · Windows Forensics
</p>

---

## 1. Project Overview

The **Windows Forensic AI Agent** is a Python-based digital forensics assistant designed to help investigators examine Windows forensic artifacts, identify potentially relevant user activity, preserve investigation findings, and generate structured forensic reports.

The project integrates three widely used forensic tools developed by Eric Zimmerman:

- **PECmd** – Parses Windows Prefetch files to investigate program execution activity.
- **MFTECmd** – Parses NTFS Master File Table ($MFT) records to examine file-system activity.
- **RECmd** – Analyzes Windows Registry hives to extract information about user activity and system configuration.

The parsed forensic data is provided to a Gemini AI-powered assistant, which helps investigators interpret evidence and answer questions in natural language.

The project also includes a set of specialized forensic skills that guide the AI agent in evidence handling, program execution analysis, persistence investigation, and report writing.

### Main objectives

- Automate the execution of common Windows forensic tools through Python.
- Extract useful information from Windows forensic artifacts.
- Allow investigators to ask questions about collected evidence using natural language.
- Record investigation findings with their corresponding evidence sources.
- Generate structured Markdown forensic reports.
- Apply forensic investigation guidelines through specialized AI skills.

---

## 2. System Architecture

The project follows a modular architecture in which Python coordinates the forensic tools, manages evidence, and communicates with Gemini AI.

### Investigation workflow

1. **Evidence collection:** Windows forensic artifacts are placed in the working evidence directory.
2. **Artifact parsing:** Python executes PECmd, MFTECmd, and RECmd.
3. **Data extraction:** The application reads the generated CSV results and extracts up to 20 useful rows per parser output.
4. **AI analysis:** The collected information and forensic skills are provided to Gemini AI.
5. **Investigation:** The investigator asks questions and receives AI-assisted explanations.
6. **Finding management:** Findings can be saved with descriptions, evidence sources, source rows, and confidence levels.
7. **Report generation:** The application generates a Markdown report based on the saved findings.

### Architecture diagram

```text
             Windows Forensic Artifacts
                         |
          +--------------+--------------+
          |              |              |
       Prefetch          MFT       Registry Hives
          |              |              |
        PECmd          MFTECmd         RECmd
          |              |              |
          +--------------+--------------+
                         |
                  Python Application
                         |
              CSV Evidence Extraction
                         |
                  Gemini AI Agent
                         |
             +-----------+-----------+
             |           |           |
          Questions   Findings    AI Report
             |           |           |
             +-----------+-----------+
                         |
                   output/
```

---

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python 3.11+ | Main programming language |
| Google Gemini AI | AI-assisted forensic analysis |
| PECmd | Windows Prefetch analysis |
| MFTECmd | NTFS MFT analysis |
| RECmd | Windows Registry analysis |
| Pandas | Reading and processing CSV results |
| python-dotenv | Loading environment variables |
| Pytest | Automated testing |

### Eric Zimmerman forensic tools

**PECmd – Prefetch Explorer Command Line**

PECmd parses Windows Prefetch files (`.pf`), which can provide information about program execution, including execution counts and recorded execution times.

**MFTECmd – MFT Explorer Command Line**

MFTECmd parses the NTFS Master File Table. Its output provides information about file-system records and associated timestamps.

**RECmd – Registry Explorer Command Line**

RECmd parses Windows Registry hives and can extract information related to user activity, application usage, and system configuration.

The project uses the `UserActivity.reb` batch file supplied with RECmd to extract selected Registry information.

---

## 4. AI Skills

The project includes four specialized skill files. These provide the AI assistant with investigation guidance and reporting instructions.

| Skill | Description |
|---|---|
| `evidence-safety` | Explains evidence preservation, working copies, evidence integrity, and investigation limitations. |
| `program-execution` | Guides the interpretation of Prefetch and MFT evidence. |
| `persistence-and-usb` | Provides guidance for investigating Registry artifacts related to persistence, USB devices, and user activity. |
| `report-writing` | Defines the structure and standards for clear, evidence-based forensic reports. |

Each skill is stored in its own directory:

```text
skills/
├── evidence-safety/
│   └── SKILL.md
├── program-execution/
│   └── SKILL.md
├── persistence-and-usb/
│   └── SKILL.md
└── report-writing/
    └── SKILL.md
```

The agent loads these skills and includes their instructions in the prompts sent to Gemini AI.

---

## 5. Project Structure

```text
Windows-Forensic-AI-Agent/
│
├── src/
│   ├── agent.py
│   ├── findings.py
│   ├── forensic_tools.py
│   └── main.py
│
├── skills/
│   ├── evidence-safety/
│   │   └── SKILL.md
│   ├── program-execution/
│   │   └── SKILL.md
│   ├── persistence-and-usb/
│   │   └── SKILL.md
│   └── report-writing/
│       └── SKILL.md
│
├── output/
│   ├── findings.json
│   └── report.md
│
├── data/
│   └── working/
│       ├── prefetch/
│       ├── mft/
│       └── registry/
│
├── zimmerman_tools/
│   ├── PECmd/
│   ├── MFTECmd/
│   └── RECmd/
│
├── test_findings.py
├── test_forensic_tools.py
├── .env
├── .gitignore
└── README.md
```

**Important:** The `data/`, `zimmerman_tools/`, `.env`, and virtual environment directories are excluded from GitHub. They must be prepared locally before running the application.

### Main Python modules

- `src/agent.py`: Loads the AI configuration and skills, collects forensic evidence, communicates with Gemini, and manages the investigation workflow.
- `src/forensic_tools.py`: Provides Python wrappers for PECmd, MFTECmd, and RECmd.
- `src/findings.py`: Saves and retrieves investigation findings using JSON.
- `src/main.py`: Application entry point.

---

## 6. Dataset

The project uses publicly available Windows forensic artifacts from:

**TRACE Forensic Toolkit**

https://github.com/Gadzhovski/TRACE-Forensic-Toolkit

The dataset contains Windows artifacts that can be used to demonstrate forensic investigation techniques.

The extracted evidence is organized under:

```text
data/working/
├── prefetch/
├── mft/
└── registry/
```

The project uses the available Prefetch files, an NTFS MFT artifact, and Registry hive samples.

**Note:** The Registry samples available in the current dataset are not guaranteed to contain every Windows Registry hive. For example, a SOFTWARE hive was not available in the analyzed sample set.

---

## 7. Installation and Setup

### Requirements

Before running the application, install:

- Windows 10 or Windows 11.
- Python 3.11 or later.
- Git.
- A compatible .NET runtime required by the installed Zimmerman tool versions.
- Google Gemini API key.

### Step 1 – Clone the repository

```powershell
git clone https://github.com/Muslimeslam/Windows-Forensic-AI-Agent.git

cd Windows-Forensic-AI-Agent
```

### Step 2 – Create a virtual environment

```powershell
python -m venv .venv

.venv\Scripts\Activate.ps1
```

### Step 3 – Install Python dependencies

```powershell
python -m pip install --upgrade pip

pip install openai python-dotenv pandas pydantic pytest google-genai
```

### Step 4 – Install Eric Zimmerman tools

Download the required tools from their official repositories:

- PECmd: https://github.com/EricZimmerman/PECmd
- MFTECmd: https://github.com/EricZimmerman/MFTECmd
- RECmd: https://github.com/EricZimmerman/RECmd

Place the executables in the following locations:

```text
zimmerman_tools/
├── PECmd/
│   └── PECmd.exe
├── MFTECmd/
│   └── MFTECmd.exe
└── RECmd/
    ├── RECmd.exe
    └── BatchExamples/
        └── UserActivity.reb
```

Make sure the required .NET runtime is installed for the versions of the tools being used.

### Step 5 – Prepare forensic evidence

Download the TRACE Forensic Toolkit dataset:

https://github.com/Gadzhovski/TRACE-Forensic-Toolkit

Extract the required artifacts and organize them under `data/working/`.

The application expects Prefetch files, an MFT file, and Registry hive files in their corresponding directories.

### Step 6 – Configure Gemini AI

Create a `.env` file in the project root directory.

Add your Gemini API configuration:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
GEMINI_MODEL=gemini-3.5-flash-lite
```

Replace `YOUR_GEMINI_API_KEY` with your own API key.

You can obtain a Gemini API key from:

https://aistudio.google.com/apikey

**Security warning:** Never upload your `.env` file or API key to GitHub. The `.gitignore` file is configured to exclude `.env`.

---

## 8. Running the Application

After completing the installation and configuration steps, activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

Run the application:

```powershell
python -m src.agent
```

The application provides an interactive workflow for asking forensic questions, saving findings, generating reports, and exiting the application.

---

## 9. Findings Management

The application includes a finding management module that stores investigation findings in:

```text
output/findings.json
```

Each finding contains:

- Finding ID.
- Finding title.
- Description.
- Source evidence file.
- Source row.
- Confidence level.
- Creation timestamp.

Example:

```json
{
    "id": 1,
    "title": "Potential OneDrive Artifact",
    "description": "A OneDrive-related Registry artifact was identified.",
    "source_file": "NTUSER-WIN10.DAT",
    "source_row": 1,
    "confidence": "Low",
    "created_at": "2026-12-08T..."
}
```

Findings are saved through the application's interactive finding-management workflow.

The source file and row are retained to help investigators trace each observation back to the parsed evidence.

---

## 10. Forensic Report Generation

The application can generate a Markdown forensic report using the saved findings and the report-writing skill.

The generated report is stored at:

```text
output/report.md
```

The report includes sections such as:

1. Executive Summary.
2. Investigation Scope.
3. Evidence Sources.
4. Tools and Methodology.
5. Findings.
6. Limitations.
7. Conclusion.

The report is intended to provide a structured overview of the investigation and its observations.

All findings should be reviewed by a human investigator before being treated as established facts.

---

## 11. Testing

The project includes automated tests for the findings module and forensic tool wrappers.

Run the project tests using:

```powershell
python -m pytest -v .\test_findings.py .\test_forensic_tools.py
```

The current project test results:

```text
4 passed
```

These tests verify important functionality, including finding storage and forensic tool wrapper behavior.

---

## 12. Example Investigation Results

During the demonstration investigation, the application processed the available forensic artifacts and identified several observations.

Examples include:

| Artifact | Observation |
|---|---|
| Prefetch | An `ONEDRIVE.EXE` execution record was identified, with a recorded run count of 2. |
| Registry | OneDrive-related Registry information was identified. |
| TypedURLs | Browser URL history entries were identified, including Spotify and other domains. |
| ComDlg32 | File references such as `ash.png` and `ash_0.png` were identified in Open/Save dialog history. |

These observations are examples from the analyzed dataset, not proof of malicious activity.

Forensic artifacts must be interpreted in context and correlated with other evidence before drawing conclusions.

---

## 13. Evidence Handling and Limitations

The project follows several important forensic principles:

- Preserve original evidence and conduct analysis on working copies.
- Keep generated output separate from original evidence.
- Record the source file and row for saved findings.
- Distinguish observed evidence from AI-generated interpretation.
- Avoid unsupported conclusions.
- Consider timestamp and system-context limitations when correlating artifacts.

### Current implementation limitations

- The application extracts a maximum of 20 rows per parser output for AI analysis.
- The AI assistant supports forensic interpretation but does not replace a qualified forensic investigator.
- Evidence integrity hashing is described in the evidence-safety skill, but automatic pre-analysis and post-analysis SHA-256 verification is not currently implemented.
- The current RECmd wrapper uses the `UserActivity.reb` batch file.
- Not every possible Windows artifact or Registry hive is supported.
- Findings are saved through an interactive workflow rather than automatically generated through autonomous AI function calling.
- Artifacts from different systems or operating-system versions must not be assumed to belong to the same timeline without supporting evidence.

---

## 14. Future Improvements

Potential future improvements include:

- Automated SHA-256 evidence integrity verification.
- Support for additional Windows Registry hives and forensic artifacts.
- Automatic correlation of Prefetch, MFT, and Registry timestamps when host identity and time context are established.
- More advanced timeline analysis.
- Automated finding extraction with human approval.
- Exporting reports to PDF.
- Improved graphical user interface.
- Additional forensic skills and investigation playbooks.

---

## 15. Disclaimer

This project was developed for educational purposes as part of a Windows Digital Forensics and Incident Response assignment.

The AI-generated analysis is intended to assist investigators, not replace professional forensic examination.

All conclusions must be independently verified against the original forensic evidence.

---

## 16. Author and Repository

**Project:** Windows Forensic AI Agent

**GitHub Repository:**

https://github.com/Muslimeslam/Windows-Forensic-AI-Agent

**Dataset:**

https://github.com/Gadzhovski/TRACE-Forensic-Toolkit

**Forensic Tools:**

https://github.com/EricZimmerman

---

<p align="center">
  <strong>Windows Forensic AI Agent – AI-Assisted Digital Forensics</strong>
</p>

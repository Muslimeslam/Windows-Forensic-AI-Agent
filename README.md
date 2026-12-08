\# Windows Forensic AI Agent



\## Project Overview

A Python AI forensic assistant that analyzes Windows artifacts using Eric Zimmerman's forensic tools and Gemini AI.



\## Tools Used

\- PECmd: Parses Prefetch artifacts.

\- MFTECmd: Parses NTFS MFT records.

\- RECmd: Analyzes Windows Registry hives.

\- Gemini AI: Assists with forensic analysis and report writing.



\## Dataset

Source: https://github.com/Gadzhovski/TRACE-Forensic-Toolkit



Extracted artifacts are stored in `data/working/`.



\## Requirements

\- Windows

\- Python 3.11+

\- .NET runtime

\- Gemini API key



Install dependencies:



```powershell

pip install openai python-dotenv pandas pydantic pytest google-genai


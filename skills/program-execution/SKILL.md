\# Program Execution Analysis



\## Purpose

Analyze Windows program execution artifacts using PECmd and MFTECmd.



\## Tools

\- PECmd.exe: Parses Windows Prefetch artifacts.

\- MFTECmd.exe: Parses NTFS Master File Table ($MFT) records.



\## Prefetch Analysis

Review:

\- Executable name

\- Executable path

\- Run count

\- Last execution timestamps

\- Referenced files

\- Volume information



\## MFT Analysis

Review:

\- File and directory names

\- Full file paths

\- File record numbers

\- Parent directory references

\- SI (Standard Information) timestamps

\- FN (File Name) timestamps

\- Deleted and in-use record status



\## Interpretation

\- Prefetch can indicate Windows-recorded execution-related activity.

\- Prefetch does not automatically establish who launched a program.

\- Run counts and timestamps must be interpreted in context.

\- Missing Prefetch does not prove a program was never executed.

\- MFT records describe filesystem metadata, not proof of program execution.

\- SI and FN timestamp differences do not independently prove timestomping.

\- In-use status does not prove file integrity or execution.



\## Output

Summarize relevant observations with:

\- Program or file name

\- Execution-related timestamps, where available

\- Run count, where available

\- File path

\- Evidence filename

\- Relevant record or row

\- Limitations


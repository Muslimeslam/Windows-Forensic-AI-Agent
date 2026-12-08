\# Evidence Safety



\## Purpose

Protect forensic evidence and maintain integrity throughout an investigation.



\## Evidence Integrity

\- Never modify original evidence files.

\- Work only on verified forensic copies.

\- Calculate and record SHA-256 hashes before analysis.

\- Calculate SHA-256 hashes again after analysis.

\- Compare before-and-after hashes to verify evidence integrity.

\- If hashes differ, stop and report the integrity issue.



\## Rules

\- Never write to, move, rename, or delete original evidence.

\- Preserve original filenames and directory structure.

\- Treat source evidence as read-only.

\- Record the source path of every artifact.

\- Do not overwrite original evidence.

\- Store generated results only in the output directory.

\- Preserve timestamps and metadata where possible.

\- Do not claim evidence proves something it only suggests.

\- Distinguish facts, interpretations, and hypotheses.

\- Record tool names and processing results.

\- Report errors and incomplete parsing honestly.



\## Reporting

Every finding must include:

\- Finding description

\- Evidence source

\- Relevant record or row

\- Confidence level

\- Limitations

\- Evidence hash when available


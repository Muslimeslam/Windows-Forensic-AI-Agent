\# Persistence and USB Analysis



\## Purpose

Investigate Windows Registry and filesystem artifacts for persistence mechanisms, removable-device activity, and user activity.



\## Tool

\- RECmd.exe: Parses Windows Registry hives using batch processing and registry analysis.



\## Registry Artifacts

Review relevant keys such as:

\- Run

\- RunOnce

\- Services

\- USBSTOR

\- MountedDevices

\- UserAssist

\- Shell folders

\- MountPoints2

\- TypedURLs

\- ComDlg32



\## Analysis

Look for:

\- Programs configured to start automatically

\- Service installation information

\- USB device identifiers

\- Device connection history

\- User activity traces

\- Registry timestamps and relevant values



\## Interpretation

\- Registry values must be interpreted in context.

\- A registry search hit is not automatically evidence of persistence.

\- A USB registry entry may indicate historical device registration, not necessarily current connection.

\- Registry timestamps must not automatically be interpreted as the exact time of user activity.

\- Correlate registry findings with timestamps and filesystem records where appropriate.

\- Do not assume different registry hives belong to the same computer.



\## Reporting

Include:

\- Registry hive

\- Registry key and value

\- Relevant data

\- Source file and row

\- Timestamp, where available

\- Interpretation

\- Confidence and limitations


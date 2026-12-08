# Digital Forensics Investigation Report

## 1. Executive Summary
This digital forensic report details the analysis of specific artifacts recovered from provided forensic data sources, including Windows Registry hives and Prefetch files. The investigation focused on program execution history, browser-related URL references, and file dialog interactions. 

Key observations include evidence of execution-related Prefetch activity for `ONEDRIVE.EXE`, domain presence within Internet Explorer registry settings, TypedURLs history, and OpenSave MRU references to image files. All findings are documented with their respective source files, confidence levels, and analytical limitations. No broader claims of attribution or intent are established beyond what is directly supported by the recorded artifacts.

## 2. Investigation Scope
The scope of this examination is limited to the analysis of the provided forensic working files and parsed tool outputs. Objectives included:
- Reviewing Windows Prefetch data to identify recorded program execution events.
- Examining Windows Registry hives (`NTUSER-WIN10.DAT`) for user activity traces, including browser-related configuration domains, typed URLs, and common dialog Open/Save MRU histories.
- Maintaining strict evidence integrity and adhering to objective reporting standards by distinguishing direct observations from interpretations.

## 3. Evidence Sources
The analysis examined the following source files and generated outputs:
- `data/working/registry/NTUSER-WIN10.DAT` — Windows user registry hive.
- `output/pecmd_python/20261208010008_PECmd_Output.csv` — Parsed Prefetch analysis results generated via PECmd.
- `output/recmd_useractivity/20261208010826_RECmd_Batch_UserActivity_Output.csv` — Parsed user activity registry analysis results generated via RECmd.

*(Note: Pre- and post-analysis SHA-256 integrity hashes must be calculated and verified against these source files in accordance with evidence-safety protocols.)*

## 4. Tools and Methods
The following specialized forensic tools and processing methods were utilized:
- **PECmd.exe**: Used to parse Windows Prefetch artifacts to extract execution counts, last run timestamps, and referenced file paths.
- **RECmd.exe**: Used for batch processing and parsing Windows Registry hives to analyze user activity artifacts such as TypedURLs, MRU lists, and configuration settings.

## 5. Findings

### Finding 1: OneDrive domain present in browser-related registry value
- **Observation:** The default value of `Software\Microsoft\Internet Explorer\FlipAhead\SupportWhenSecure` in `NTUSER-WIN10.DAT` contains a list of website domains, including `onedrive.live.com`.
- **Interpretation:** This establishes the presence of the domain in the registry data but does not prove that the user visited the website, signed in, or executed OneDrive.
- **Evidence Source File:** `data/working/registry/NTUSER-WIN10.DAT`
- **Relevant Record / Row:** `Software\Microsoft\Internet Explorer\FlipAhead\SupportWhenSecure (default value)`
- **Timestamp:** None available
- **Confidence Level:** Low
- **Limitations:** Registry configuration entries or default MRU/support lists do not confirm active user browsing behavior or successful connection to the listed domains.

### Finding 2: OneDrive executable recorded in Prefetch
- **Observation:** `ONEDRIVE.EXE` has a Prefetch record showing a run count of 2 and a last run time of `2015-05-14 22:11:05`.
- **Interpretation:** This supports Windows-recorded execution-related activity but does not establish successful application operation or user intent.
- **Evidence Source File:** `output/pecmd_python/20261208010008_PECmd_Output.csv`
- **Relevant Record / Row:** `ONEDRIVE.EXE-7E152375.pf`
- **Timestamp:** `2015-05-14 22:11:05` (Last Run)
- **Confidence Level:** Medium
- **Limitations:** Prefetch indicates that the operating system recorded an execution event, but it does not prove who initiated the process, whether the application functioned successfully after launch, or that current system state matches historical execution.

### Finding 3: Internet Explorer TypedURLs records
- **Observation:** The `NTUSER-WIN10.DAT` UserActivity output contains TypedURLs entries for `catnews.com`, `spotify.com`, `pintrest.com`, `webmail.student.greendale.xyz`, and a Microsoft redirect URL. The entries include timestamps for the first four URLs.
- **Interpretation:** These records indicate URLs stored in the Internet Explorer TypedURLs artifact but do not prove successful page loading or the identity of the person who entered them.
- **Evidence Source File:** `output/recmd_useractivity/20261208010826_RECmd_Batch_UserActivity_Output.csv`
- **Relevant Record / Row:** `Internet Explorer TypedURLs: url1 through url5`
- **Timestamp:** Recorded for the first four URLs (specific chronological details governed by source row metadata).
- **Confidence Level:** Medium
- **Limitations:** TypedURLs artifacts record items entered or populated within browser fields, but they do not confirm that a page loaded successfully or that the authorized user performed the action.

### Finding 4: Internet Explorer OpenSave MRU references image files
- **Observation:** The `NTUSER-WIN10.DAT` UserActivity output contains `ComDlg32\OpenSavePidlMRU` references to `ash.png` and `ash_0.png` in the Pictures library context, with an associated timestamp for `ash_0.png`.
- **Interpretation:** This supports file-dialog interaction involving these names but does not prove successful saving, modification, or execution.
- **Evidence Source File:** `output/recmd_useractivity/20261208010826_RECmd_Batch_UserActivity_Output.csv`
- **Relevant Record / Row:** `ComDlg32\OpenSavePidlMRU`
- **Timestamp:** Associated timestamp present for `ash_0.png`.
- **Confidence Level:** Medium
- **Limitations:** Open/Save MRU artifacts indicate that file names were handled via common dialog interfaces, but they do not establish whether files were fully saved, modified, or accessed outside of dialog prompts.

## 6. Timeline
*Note: In accordance with forensic rules, timestamps from disparate artifact types (Prefetch execution vs. Registry MRU/TypedURL entries) are not combined into a single unified timeline because their exact chronological relationship and system context have not been definitively established.*

- **2015-05-14 22:11:05** — `ONEDRIVE.EXE` last run time recorded in Prefetch (`ONEDRIVE.EXE-7E152375.pf`).

## 7. Limitations and Uncertainty
- **Attribution:** No evidence is present to definitively attribute actions (such as typing URLs or interacting with file dialogs) to a specific individual user.
- **Application State:** Prefetch records and registry artifacts indicate system-recorded traces and historical interactions; they do not prove successful application operation, file modification, or intent.
- **Scope Limitations:** Analysis is restricted to the specific data objects and parsed CSV outputs provided; missing artifacts or parsing limitations must be considered when evaluating broader system activities.

## 8. Conclusion
The analysis of the provided evidence establishes limited, verifiable traces of program execution (`ONEDRIVE.EXE`), website domain presence within registry configurations, browser typed URL records, and file-dialog interactions involving image file names (`ash.png` and `ash_0.png`). While these artifacts demonstrate that specific operating system events and user interface interactions occurred, the evidence does not establish user intent, successful application functionality, or definitive attribution. All conclusions remain strictly bounded by the observed data and associated technical limitations.

import csv
import subprocess
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
TOOLS_DIR = BASE_DIR / "zimmerman_tools"
OUTPUT_DIR = BASE_DIR / "output"


def run_command(command):
    """Run a forensic tool safely and return its output."""
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=300,
        check=False
    )

    return {
        "returncode": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr
    }



def read_csv_rows(folder, limit=20):
    """Read up to 20 rows from the newest CSV file."""
    folder = Path(folder)

    csv_files = sorted(
        folder.glob("*.csv"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not csv_files:
        return []

    # Allow large forensic CSV fields
    csv.field_size_limit(10_000_000)

    with csv_files[0].open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))[:limit]

    """Read up to 20 rows from the newest CSV file."""
    folder = Path(folder)

    csv_files = sorted(
        folder.glob("*.csv"),
        key=lambda file: file.stat().st_mtime,
        reverse=True
    )

    if not csv_files:
        return []

    with csv_files[0].open(
        "r", encoding="utf-8-sig", newline=""
    ) as file:
        return list(csv.DictReader(file))[:limit]


def run_pecmd(prefetch_dir):
    """Parse Prefetch files using PECmd."""
    output = OUTPUT_DIR / "pecmd_python"
    output.mkdir(parents=True, exist_ok=True)

    command = [
        str(TOOLS_DIR / "PECmd" / "PECmd.exe"),
        "-d", str(prefetch_dir),
        "--csv", str(output)
    ]

    result = run_command(command)
    result["rows"] = read_csv_rows(output)

    return result


def run_mftecmd(mft_path):
    """Parse an MFT file using MFTECmd."""
    output = OUTPUT_DIR / "mftecmd_python"
    output.mkdir(parents=True, exist_ok=True)

    command = [
        str(TOOLS_DIR / "MFTECmd" / "MFTECmd.exe"),
        "-f", str(mft_path),
        "--csv", str(output)
    ]

    result = run_command(command)
    result["rows"] = read_csv_rows(output)

    return result



def run_recmd(hive_path, search_term=None):
    """Parse user activity artifacts using RECmd batch processing."""
    output = OUTPUT_DIR / "recmd_python"
    output.mkdir(parents=True, exist_ok=True)

    batch_file = (
        TOOLS_DIR / "RECmd" / "BatchExamples" / "UserActivity.reb"
    )

    command = [
        str(TOOLS_DIR / "RECmd" / "RECmd.exe"),
        "-f", str(hive_path),
        "--bn", str(batch_file),
        "--csv", str(output)
    ]

    result = run_command(command)
    result["rows"] = read_csv_rows(output, limit=20)

    return result

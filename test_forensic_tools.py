from pathlib import Path
from src.forensic_tools import run_pecmd, run_mftecmd, run_recmd

BASE = Path(__file__).resolve().parent


def test_pecmd():
    result = run_pecmd(BASE / "data" / "working" / "prefetch")
    assert result["returncode"] == 0
    assert len(result["rows"]) <= 20


def test_mftecmd():
    result = run_mftecmd(BASE / "data" / "working" / "mft" / "MFT")
    assert result["returncode"] == 0
    assert len(result["rows"]) <= 20


def test_recmd():
    result = run_recmd(
        BASE / "data" / "working" / "registry" / "NTUSER-WIN10.DAT",
        "OneDrive"
    )
    assert result["returncode"] == 0
    assert len(result["rows"]) <= 20

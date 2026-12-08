import src.findings as findings


def test_save_and_get_finding(tmp_path, monkeypatch):
    monkeypatch.setattr(
        findings,
        "FINDINGS_FILE",
        tmp_path / "findings.json"
    )

    saved = findings.save_finding(
        title="Test Prefetch Finding",
        description="Testing the findings storage system.",
        source_file="test evidence.pf",
        source_row=1,
        confidence="Medium"
    )

    results = findings.get_findings()

    assert saved["title"] == "Test Prefetch Finding"
    assert len(results) == 1
    assert results[0]["source_file"] == "test evidence.pf"

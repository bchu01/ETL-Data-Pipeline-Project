import json

import pandas as pd

from main import run_pipeline


def test_pipeline_sample_output(tmp_path):
    cleaned_path, summary_path = run_pipeline("data/penguins_sample.csv", tmp_path)
    cleaned = pd.read_csv(cleaned_path)
    summary = pd.read_csv(summary_path)
    metrics = json.loads((tmp_path / "run_metrics.json").read_text())

    assert len(cleaned) == 4
    assert len(summary) == 3
    assert summary.loc[0, "species"] == "Adelie"
    assert summary.loc[0, "observation_count"] == 2
    assert metrics["records_read"] == 5
    assert metrics["records_rejected"] == 1
    assert metrics["cleaned_records_written"] == 4
    assert metrics["summary_groups_written"] == 3
    assert metrics["records_read"] == (
        metrics["cleaned_records_written"] + metrics["records_rejected"]
    )
    assert metrics["elapsed_seconds"] >= 0
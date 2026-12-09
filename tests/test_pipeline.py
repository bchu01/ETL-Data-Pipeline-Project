import pandas as pd

from main import run_pipeline


def test_pipeline_sample_output(tmp_path):
    cleaned_path, summary_path = run_pipeline("data/penguins_sample.csv", tmp_path)
    cleaned = pd.read_csv(cleaned_path)
    summary = pd.read_csv(summary_path)

    assert len(cleaned) == 4
    assert len(summary) == 3
    assert summary.loc[0, "species"] == "Adelie"
    assert summary.loc[0, "observation_count"] == 2
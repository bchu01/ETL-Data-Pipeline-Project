import pandas as pd

from extract import extract_penguins
from load import load_penguins
from transform import (
    add_body_mass_kg,
    clean_penguins,
    keep_known_species_and_islands,
    summarize_penguins,
)


def test_load_writes_cleaned_and_summary(tmp_path):
    raw = extract_penguins("data/penguins_sample.csv")
    cleaned = add_body_mass_kg(
        keep_known_species_and_islands(clean_penguins(raw))
    )
    summary = summarize_penguins(cleaned)

    cleaned_path, summary_path = load_penguins(cleaned, summary, tmp_path)
    saved_cleaned = pd.read_csv(cleaned_path)
    saved_summary = pd.read_csv(summary_path)

    assert len(saved_cleaned) == 4
    assert "body_mass_kg" in saved_cleaned.columns
    assert "body_mass_g" not in saved_cleaned.columns
    assert len(saved_summary) == 3
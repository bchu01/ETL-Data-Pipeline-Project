import pytest
import pandas as pd

from extract import extract_penguins
from transform import (
    add_body_mass_kg,
    clean_penguins,
    keep_known_species_and_islands,
    summarize_penguins,
)


def test_sample_drops_bad_row_and_averages_adelie():
    raw = extract_penguins("data/penguins_sample.csv")
    cleaned = add_body_mass_kg(
        keep_known_species_and_islands(clean_penguins(raw))
    )
    summary = summarize_penguins(cleaned)
    adelie = summary[
        (summary["species"] == "Adelie") & (summary["island"] == "Torgersen")
    ].iloc[0]

    assert len(cleaned) == 4
    assert adelie["observation_count"] == 2
    assert adelie["average_body_mass_kg"] == pytest.approx(3.6125)
    assert adelie["average_bill_length_mm"] == pytest.approx(36.6)
    assert adelie["average_bill_depth_mm"] == pytest.approx(18.4)
    assert adelie["average_flipper_length_mm"] == pytest.approx(187)

    


def test_unknown_species_and_negative_mass_are_removed():
    raw = extract_penguins("data/penguins_sample.csv")
    bad_species = raw.iloc[[0]].copy()
    bad_species["species"] = "Adele"
    bad_mass = raw.iloc[[1]].copy()
    bad_mass["body_mass_g"] = -100
    combined = pd.concat([raw, bad_species, bad_mass], ignore_index=True)

    cleaned = keep_known_species_and_islands(clean_penguins(combined))

    assert len(cleaned) == 4
    assert "Adele" not in set(cleaned["species"])
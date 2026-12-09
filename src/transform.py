import numpy as np
import pandas as pd


# clean
MEASUREMENT_COLUMNS = [
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
]

def clean_penguins(df):
    cleaned = df.copy()
    #remove non numeric measurements (turn them into missing values)
    for i in MEASUREMENT_COLUMNS:
        cleaned[i] = pd.to_numeric(cleaned[i], errors="coerce")
    
    # allows only valid measurements
    numbers = cleaned[MEASUREMENT_COLUMNS]
    valid = np.isfinite(numbers.to_numpy()).all(axis=1) & (numbers > 0).all(axis=1).to_numpy()
    return cleaned.loc[valid].reset_index(drop=True)

# convert g to kg
def add_body_mass_kg(df):
    converted = df.copy()
    converted["body_mass_kg"] = converted["body_mass_g"] / 1000
    return converted.drop(columns=["body_mass_g"])

# only allow expected species & islands
VALID_SPECIES = ["Adelie", "Chinstrap", "Gentoo"]
VALID_ISLANDS = ["Biscoe", "Dream", "Torgersen"]

def keep_known_species_and_islands(df):
    cleaned = df.copy()
    valid = cleaned["species"].isin(VALID_SPECIES) & cleaned["island"].isin(VALID_ISLANDS)
    return cleaned.loc[valid].reset_index(drop=True)

# calculate averages
def summarize_penguins(df):
    summary = (
        df.groupby(["species", "island"], as_index=False)
        .agg(
            observation_count=("body_mass_kg", "size"),
            average_body_mass_kg=("body_mass_kg", "mean"),
            average_bill_length_mm=("bill_length_mm", "mean"),
            average_bill_depth_mm=("bill_depth_mm", "mean"),
            average_flipper_length_mm=("flipper_length_mm", "mean"),
        )
        .sort_values(["species", "island"])
        .reset_index(drop=True)
    )
    return summary
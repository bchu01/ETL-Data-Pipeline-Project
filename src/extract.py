import pandas as pd


REQUIRED_COLUMNS = [
    "species",
    "island",
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
    "sex",
    "year",
]

#check index and extract csv
def extract_penguins(path):
    missing_columns = []
    df = pd.read_csv(path)
    for i in REQUIRED_COLUMNS:
        if i not in df.columns:
            missing_columns.append(i)
    if missing_columns:
        raise ValueError(f"missing values: {missing_columns}")
    else:
        print("csv data successfully extracted!")
    return df

if __name__ == "__main__":
    penguins = extract_penguins("data/penguins_sample.csv")
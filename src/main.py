from extract import *
from transform import *
from load import *


def run_pipeline(input_path, output_dir):
    raw = extract_penguins(input_path)
    cleaned = add_body_mass_kg(
        keep_known_species_and_islands(clean_penguins(raw))
    )
    summary = summarize_penguins(cleaned)
    return load_penguins(cleaned, summary, output_dir)


if __name__ == "__main__":
    # print(run_pipeline("data/penguins_sample.csv", "output"))
    print(run_pipeline("data/penguins.csv", "output"))
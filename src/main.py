import time

from extract import *
from transform import *
from load import *


def run_pipeline(input_path, output_dir):
    started_at = time.perf_counter()
    raw = extract_penguins(input_path)
    records_read = len(raw)
    measured = clean_penguins(raw)
    labeled = keep_known_species_and_islands(measured)
    cleaned = add_body_mass_kg(labeled)
    summary = summarize_penguins(cleaned)
    records_rejected = (records_read - len(measured)) + (len(measured) - len(labeled))
    if records_read != len(cleaned) + records_rejected:
        raise ValueError("records read must equal cleaned records plus rejected records")
    metrics = {
        "records_read": records_read,
        "records_rejected": records_rejected,
        "cleaned_records_written": len(cleaned),
        "summary_groups_written": len(summary),
    }
    return load_penguins(cleaned, summary, output_dir, metrics, started_at)


if __name__ == "__main__":
    # print(run_pipeline("data/penguins_sample.csv", "output"))
    print(run_pipeline("data/penguins.csv", "output"))
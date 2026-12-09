import json
import os
import time


def load_penguins(cleaned, summary, output_dir, metrics=None, started_at=None):
    os.makedirs(output_dir, exist_ok=True)
    cleaned_path = os.path.join(output_dir, "penguins_cleaned.csv")
    summary_path = os.path.join(output_dir, "penguins_summary.csv")
    cleaned.to_csv(cleaned_path, index=False, na_rep="NA")
    summary.to_csv(summary_path, index=False)
    if metrics is not None:
        if started_at is not None:
            metrics["elapsed_seconds"] = time.perf_counter() - started_at
        metrics_path = os.path.join(output_dir, "run_metrics.json")
        with open(metrics_path, "w", encoding="utf-8") as metrics_file:
            json.dump(metrics, metrics_file, indent=2)
            metrics_file.write("\n")
    return cleaned_path, summary_path
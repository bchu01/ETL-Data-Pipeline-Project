import os

def load_penguins(cleaned, summary, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    cleaned_path = os.path.join(output_dir, "penguins_cleaned.csv")
    summary_path = os.path.join(output_dir, "penguins_summary.csv")
    cleaned.to_csv(cleaned_path, index=False, na_rep="NA")
    summary.to_csv(summary_path, index=False)
    return cleaned_path, summary_path
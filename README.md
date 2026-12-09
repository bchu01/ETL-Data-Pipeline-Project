# ETL-Data-Pipeline-Project

A containerized ETL pipeline for the Palmer Penguins dataset. It reads penguin observations, drops invalid records, converts body mass from grams to kilograms, and writes a cleaned table plus a species-island summary.

The pipeline runs with Docker. Python and uv do not need to be installed on the host.

## Architecture

![Pipeline architecture](assets/IMG_414C0F795914-1.jpeg)

`data/penguins.csv` is mounted read-only into the container. Extract reads the CSV and checks the column names. Transform drops invalid rows, converts body mass to kilograms, and summarizes by species and island. Load writes the CSV files and `run_metrics.json` to the mounted `output/` directory, which stays on the host after the container exits.

## Transformations

A row is removed when any of these measurements is missing, non-numeric, infinite, or less than or equal to zero:

- `bill_length_mm`
- `bill_depth_mm`
- `flipper_length_mm`
- `body_mass_g`

A row is also removed when `species` is not Adelie, Chinstrap, or Gentoo, or when `island` is not Biscoe, Dream, or Torgersen.

Rows with a missing `sex` are kept. Duplicate-looking rows are kept, because the dataset has no penguin id. Accepted body mass values are divided by 1000 and saved as `body_mass_kg`.

The summary has one row per species and island:

- observation count
- average body mass in kilograms
- average bill length, bill depth, and flipper length

Averages are not rounded.

On the full dataset this keeps 342 of 344 rows and writes 5 summary groups.

## Data

The input file is `data/penguins.csv`, the simplified Palmer Penguins table. `data/penguins_sample.csv` is a fixed 5-row sample used by the tests and the examples below.

Source CSV: https://raw.githubusercontent.com/allisonhorst/palmerpenguins/main/inst/extdata/penguins.csv

## Output

| File | Contents |
|---|---|
| `output/penguins_cleaned.csv` | Accepted penguins, with `body_mass_kg` |
| `output/penguins_summary.csv` | Counts and averages by species and island |
| `output/run_metrics.json` | Rows read, rows rejected, rows written, summary groups, and elapsed seconds |

`records_read` equals `cleaned_records_written` plus `records_rejected`. On the full dataset that is 344 = 342 + 2.

`expected_output/` is a committed copy of the two CSV results from `data/penguins.csv`. `output/` is gitignored because each run rewrites it, including a new elapsed time in `run_metrics.json`.

## Run with Docker

Build the image:

```bash
docker build -t palmer-penguins-etl .
```

Run the pipeline:

```bash
docker run --rm \
  -v "$(pwd)/data:/app/data:ro" \
  -v "$(pwd)/output:/app/output" \
  palmer-penguins-etl
```

Run the tests inside the image:

```bash
docker run --rm palmer-penguins-etl \
  uv run --no-sync pytest -v
```

## Run the published image

After the image is on GitHub Container Registry, a new machine can run it without building:

```bash
docker pull ghcr.io/bchu01/etl-data-pipeline-project:1.0.0
docker run --rm \
  -v "$(pwd)/data:/app/data:ro" \
  -v "$(pwd)/output:/app/output" \
  ghcr.io/bchu01/etl-data-pipeline-project:1.0.0
```

The package must be public. The repository clone still has to supply `data/penguins.csv`.

## Cloud execution

The pipeline was run on an Amazon Linux 2023 `t3.micro` instance in `us-east-1`, using an AWS Learner Lab account. Docker was installed on the instance, the repository was cloned, and the image was built there. The published `1.0.0` tag was built on an Apple Silicon Mac, so the Intel instance could not run that tag.

The container was started with `--rm`. After it exited, these files were still on the instance disk:

- `output/penguins_cleaned.csv`
- `output/penguins_summary.csv`
- `output/run_metrics.json`

The metrics file recorded 344 records read, 2 rejected, 342 cleaned records written, and 5 summary groups. The instance was terminated afterward so it would not keep spending the lab budget. A stopped Learner Lab instance starts again at the next lab session.

![EC2 output after the container exited](evidence/cloud_excecution.png)

## Credits

Penguin observations are from the Palmer Station Long Term Ecological Research program. The simplified table is distributed by the palmerpenguins package:

Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. https://allisonhorst.github.io/palmerpenguins/

Original publication:

Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus Pygoscelis). PLoS ONE 9(3): e90081. https://doi.org/10.1371/journal.pone.0090081

The penguin data is available under CC0. Pipeline code in this repository is released under the MIT License.

## Requirements

- Docker
- A clone of this repository, including `data/penguins.csv`, `pyproject.toml`, and `uv.lock`
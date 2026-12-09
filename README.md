# ETL-Data-Pipeline-Project

A containerized ETL pipeline for the Palmer Penguins dataset. It reads penguin observations, drops invalid records, converts body mass from grams to kilograms, and writes a cleaned table plus a species-island summary.

The pipeline runs with Docker. Python and uv do not need to be installed on the host.

## Architecture

![Pipeline architecture](assets/IMG_414C0F795914-1.jpeg)

`data/penguins.csv` is mounted read-only into the container. Extract reads the CSV and checks the column names. Transform drops invalid rows, converts body mass to kilograms, and summarizes by species and island. Load writes the CSV files to the mounted `output/` directory, which stays on the host after the container exits.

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

## Run with Docker

Build the image:
docker build -t palmer-penguins-etl .

Run the pipeline:
docker run --rm \
  -v "$(pwd)/data:/app/data:ro" \
  -v "$(pwd)/output:/app/output" \
  palmer-penguins-etl

Run the tests inside the image:
docker run --rm palmer-penguins-etl \
  uv run --no-sync pytest -v

Credits
Penguin observations are from the Palmer Station Long Term Ecological Research program. The simplified table is distributed by the palmerpenguins package:

Horst AM, Hill AP, Gorman KB (2020). palmerpenguins: Palmer Archipelago (Antarctica) penguin data. https://allisonhorst.github.io/palmerpenguins/

Original publication:

Gorman KB, Williams TD, Fraser WR (2014). Ecological sexual dimorphism and environmental variability within a community of Antarctic penguins (genus Pygoscelis). PLoS ONE 9(3): e90081. https://doi.org/10.1371/journal.pone.0090081

The penguin data is available under CC0. Pipeline code in this repository is released under the MIT License.

Requirements
Docker
A clone of this repository, including data/penguins.csv, pyproject.toml, and uv.lock
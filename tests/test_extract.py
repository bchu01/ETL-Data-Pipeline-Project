from extract import extract_penguins

COLUMNS = [
    "species",
    "island",
    "bill_length_mm",
    "bill_depth_mm",
    "flipper_length_mm",
    "body_mass_g",
    "sex",
    "year",
]


def test_extract_sample_shape_and_columns():
    # Arrange
    path = "data/penguins_sample.csv"
    # Act
    df = extract_penguins(path)
    # Assert
    assert df.shape == (5, 8)
    assert list(df.columns) == COLUMNS
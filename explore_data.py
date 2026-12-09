import pandas as pd

df = pd.read_csv("data/penguins.csv")
print(df.shape)
print(df.head())
print(df.isna().sum())
print(df.dtypes)


# 344 rows, 8  cols
# species, island, bill_length_mm, ... body_mass_g, sex, year
# missing values = 
'''
species               0
island                0
bill_length_mm        2
bill_depth_mm         2
flipper_length_mm     2
body_mass_g           2
sex                  11
year                  0
'''

# data types = 
'''
species                  str
island                   str
bill_length_mm       float64
bill_depth_mm        float64
flipper_length_mm    float64
body_mass_g          float64
sex                      str
year                   int64
'''

# final table should have: 
'''
- 4 size measurements (remove any rows that have empty, non-numeric, infinite, or <=0)
- keep rows even if sex is empty
- keep duplicates, theres no penguin id
- converted body_mass_g to kg (/1000)
- reject rows that are outside of the expected species and islands:
    species: ['Adelie', 'Chinstrap', 'Gentoo']
    island: ['Biscoe', 'Dream', 'Torgersen']
'''

# locate values for testing sample (tests)
sample = df.loc[[0, 152, 276, 8, 3]]
sample.to_csv("data/penguins_sample.csv", index=False, na_rep="NA")
print(sample.to_string())
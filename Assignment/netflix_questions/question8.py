import pandas as pd
df = pd.read_csv("archive/netflix_titles.csv")

country_type = df.groupby(['country', 'type']).size().unstack(fill_value=0)
print(country_type.head(20))
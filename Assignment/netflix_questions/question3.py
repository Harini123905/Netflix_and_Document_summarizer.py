import pandas as pd
df = pd.read_csv("archive/netflix_titles.csv")

top_director = df['director'].value_counts().head(1)
print("Most Popular Director:")
print(top_director)


import pandas as pd

df = pd.read_csv("C:/Users/abcom/Downloads/Assignment/archive/netflix_titles.csv")

df_2025 = df[df['release_year'] == 2025]
print("TV Shows & Movies for 2025:")
print(df_2025['type'].value_counts())
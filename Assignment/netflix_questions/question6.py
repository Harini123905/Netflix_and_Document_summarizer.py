import pandas as pd

df = pd.read_csv("archive/netflix_titles.csv")

movies = df[df['type'] == 'Movie']
longest = movies.loc[movies['title'].str.len().idxmax(), 'title']
print("Longest Movie Title:", longest)
print("Length:", len(longest), "characters")
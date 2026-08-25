import pandas as pd
df = pd.read_csv("archive/netflix_titles.csv")

tv_shows = df[df['type'] == 'TV Show'].copy()
tv_shows['cast_count'] = tv_shows['cast'].dropna().apply(lambda x: len(x.split(',')))
max_cast = tv_shows.loc[tv_shows['cast_count'].idxmax()]
print("TV Series:", max_cast['title'])
print("Cast Count:", max_cast['cast_count'])
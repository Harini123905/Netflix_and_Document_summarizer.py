import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("archive/netflix_titles.csv")

movies_country = df[df['type'] == 'Movie']['country'].value_counts().head(10)
tv_country = df[df['type'] == 'TV Show']['country'].value_counts().head(10)

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

axes[0].barh(movies_country.index, movies_country.values, color='#ff6b6b')
axes[0].set_title("Top 10 Countries - Movies")
axes[0].set_xlabel("Count")

axes[1].barh(tv_country.index, tv_country.values, color='#4ecdc4')
axes[1].set_title("Top 10 Countries - TV Shows")
axes[1].set_xlabel("Count")

plt.tight_layout()
plt.show()
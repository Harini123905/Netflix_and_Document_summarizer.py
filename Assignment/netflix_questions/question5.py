import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("archive/netflix_titles.csv")

year_dist = df.groupby(['release_year', 'type']).size().unstack(fill_value=0)
print(year_dist)
year_dist.plot(kind='line', figsize=(12, 5), title='TV Shows vs Movies Over Years')
plt.xlabel("Year")
plt.ylabel("Count")
plt.tight_layout()
plt.show()
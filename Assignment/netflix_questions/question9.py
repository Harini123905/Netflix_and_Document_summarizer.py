import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("archive/netflix_titles.csv")

type_counts = df['type'].value_counts()
plt.figure(figsize=(6, 6))
plt.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', colors=['#ff6b6b', '#4ecdc4'])
plt.title("Composition of TV Shows and Movies on Netflix")
plt.tight_layout()
plt.show()
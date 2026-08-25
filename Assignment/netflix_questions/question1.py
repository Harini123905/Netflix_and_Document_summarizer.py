import pandas as pd
df = pd.read_csv("archive/netflix_titles.csv")

print("Shape:", df.shape)
print("Size:", df.size)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nMemory Usage:")
print(df.memory_usage(deep=True))
print("Total Memory:", df.memory_usage(deep=True).sum(), "bytes")
print("\nDatatypes:")
print(df.dtypes)
import pandas as pd
df = pd.read_csv("archive/netflix_titles.csv")

print("Numerical Columns:")
print(df.describe())

cat_cols = df.select_dtypes(include='str').columns
for col in cat_cols:
    print(f"\nColumn: {col}")
    print(f"  Mode: {df[col].mode()[0]}")
    print(f"  Unique Values: {df[col].nunique()}")
    print(f"  Top 3:\n{df[col].value_counts().head(3)}")
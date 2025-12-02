import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("movies.csv")

# Show basic info
print(df.head())
print(df.info())
print(df.describe())

# Handle missing ratings (simple drop)
df = df.dropna(subset=["rating"])

# Plot rating distribution
plt.figure(figsize=(7,5))
plt.hist(df["rating"], bins=20)
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.show()

# Average rating per genre
genre_mean = df.groupby("genre")["rating"].mean().sort_values()

plt.figure(figsize=(10,5))
genre_mean.plot(kind="bar")
plt.title("Average Rating by Genre")
plt.ylabel("Average Rating")
plt.show()

# Correlation heatmap
plt.figure(figsize=(7,6))
sns.heatmap(df.corr(), annot=True, fmt=".2f")
plt.title("Correlation Heatmap")
plt.show()
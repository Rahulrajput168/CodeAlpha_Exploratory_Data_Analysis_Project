import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Load dataset
df = pd.read_csv("dataset/netflix_titles.csv")

# Improve graph style
sns.set(style="whitegrid")

# -------------------------------
# 1. Movies vs TV Shows
# -------------------------------
plt.figure(figsize=(6,4))
sns.countplot(data=df, x="type")
plt.title("Movies vs TV Shows")
plt.savefig("output/movies_vs_tvshows.png")
plt.show()

# -------------------------------
# 2. Top 10 Ratings
# -------------------------------
plt.figure(figsize=(10,5))
df["rating"].value_counts().head(10).plot(kind="bar")
plt.title("Top 10 Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.savefig("output/top_ratings.png")
plt.show()

# -------------------------------
# 3. Release Year Distribution
# -------------------------------
plt.figure(figsize=(10,5))
sns.histplot(df["release_year"], bins=30)
plt.title("Release Year Distribution")
plt.savefig("output/release_year.png")
plt.show()

# -------------------------------
# 4. Top 10 Countries
# -------------------------------
plt.figure(figsize=(10,5))
country = df["country"].fillna("Unknown").value_counts().head(10)
sns.barplot(x=country.values, y=country.index)
plt.title("Top 10 Countries")
plt.savefig("output/top_countries.png")
plt.show()

# -------------------------------
# 5. Pie Chart
# -------------------------------
plt.figure(figsize=(6,6))
df["type"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Movies vs TV Shows")
plt.savefig("output/pie_chart.png")
plt.show()

print("\nAll graphs generated successfully!")
print("Graphs are saved inside the 'output' folder.")
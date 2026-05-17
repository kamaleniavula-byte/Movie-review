import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

url = "https://raw.githubusercontent.com/justmarkham/DAT8/master/data/u.item"
columns = [
    "movie_id",
    "movie_title",
    "release_date",
    "video_release_date",
    "IMDb_URL",
    "unknown",
    "Action",
    "Adventure",
    "Animation",
    "Childrens",
    "Comedy",
    "Crime",
    "Documentary",
    "Drama",
    "Fantasy",
    "Film-Noir",
    "Horror",
    "Musical",
    "Mystery",
    "Romance",
    "Sci-Fi",
    "Thriller",
    "War",
    "Western",
]

df = pd.read_csv(url, sep="|", names=columns, encoding="latin-1")

print("--- MOVIE DATASET SAMPLE ---")
print(df[["movie_title", "release_date"]].head(3))

genre_counts = df[columns[5:]].sum().sort_values(ascending=False).head(5)

plt.figure(figsize=(10, 5))
sns.barplot(x=genre_counts.values, y=genre_counts.index, palette="viridis")
plt.title("Top 5 Most Frequent Movie Genres")
plt.xlabel("Number of Movies")
plt.ylabel("Genre")

plt.tight_layout()
plt.savefig("movie_genre_report.png")
print(
    "\nAnalysis complete! Visualizations saved successfully as 'movie_genre_report.png'."
)
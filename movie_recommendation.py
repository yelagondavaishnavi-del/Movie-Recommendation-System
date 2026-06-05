import pandas as pd

# Load dataset
movies = pd.read_csv("movies.csv")

print("Available Genres:")
print(movies["Genre"].unique())

genre = input("\nEnter your favorite genre: ")

recommended = movies[movies["Genre"].str.lower() == genre.lower()]

if len(recommended) > 0:
    print("\nRecommended Movies:")
    print(recommended[["Movie", "Rating", "Year"]])
else:
    print("No movies found in that genre.")
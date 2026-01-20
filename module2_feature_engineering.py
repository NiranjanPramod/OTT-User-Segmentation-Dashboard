import pandas as pd

# ==============================
# MODULE 2: FEATURE ENGINEERING
# ==============================

# Load merged data from Module 1 output
# (If you saved merged data, load it here. Otherwise reload raw files)

MOVIES_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\movies.dat"
RATINGS_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\ratings.dat"

movies = pd.read_csv(
    MOVIES_PATH,
    sep="::",
    engine="python",
    names=["movieId", "title", "genres"],
    encoding="latin-1"
)

ratings = pd.read_csv(
    RATINGS_PATH,
    sep="::",
    engine="python",
    names=["userId", "movieId", "rating", "timestamp"]
)

# Merge datasets
df = pd.merge(ratings, movies, on="movieId")

print("Merged Dataset Shape:", df.shape)

# ==============================
# FEATURE 1: Total Movies Watched
# ==============================
movies_watched = df.groupby("userId")["movieId"].count().reset_index()
movies_watched.columns = ["userId", "total_movies_watched"]

# ==============================
# FEATURE 2: Average Rating
# ==============================
avg_rating = df.groupby("userId")["rating"].mean().reset_index()
avg_rating.columns = ["userId", "avg_rating"]

# ==============================
# FEATURE 3: Rating Standard Deviation
# ==============================
rating_std = df.groupby("userId")["rating"].std().reset_index()
rating_std.columns = ["userId", "rating_std"]
rating_std["rating_std"] = rating_std["rating_std"].fillna(0)

# ==============================
# FEATURE 4: Genre Diversity
# ==============================
df["genre_count"] = df["genres"].apply(lambda x: len(x.split("|")))
genre_diversity = df.groupby("userId")["genre_count"].mean().reset_index()
genre_diversity.columns = ["userId", "genre_diversity"]

# ==============================
# FEATURE 5: User Activity (Months Active)
# ==============================
df["timestamp"] = pd.to_datetime(df["timestamp"], unit="s")
activity = df.groupby("userId")["timestamp"].agg(
    lambda x: (x.max() - x.min()).days / 30
).reset_index()
activity.columns = ["userId", "active_months"]

# ==============================
# Combine All Features
# ==============================
user_features = movies_watched \
    .merge(avg_rating, on="userId") \
    .merge(rating_std, on="userId") \
    .merge(genre_diversity, on="userId") \
    .merge(activity, on="userId")

print("\nUser Feature Dataset Shape:", user_features.shape)
print("\nUser Feature Sample:")
print(user_features.head())

# Save for next modules
OUTPUT_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\user_features.csv"
user_features.to_csv(OUTPUT_PATH, index=False)

print("\nModule 2 Completed ✅")
print("Feature file saved at:", OUTPUT_PATH)

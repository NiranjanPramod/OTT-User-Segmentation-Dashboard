import pandas as pd

# ==============================
# MODULE 1: DATA COLLECTION
# ==============================

# ---------- File Paths ----------
MOVIES_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\movies.dat"
RATINGS_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\ratings.dat"
USERS_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\users.dat"

# ---------- Load Datasets ----------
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

users = pd.read_csv(
    USERS_PATH,
    sep="::",
    engine="python",
    names=["userId", "gender", "age", "occupation", "zip"],
    encoding="latin-1"
)

# ---------- Basic Info ----------
print("Movies Dataset Shape:", movies.shape)
print("Ratings Dataset Shape:", ratings.shape)
print("Users Dataset Shape:", users.shape)

print("\nMovies Sample:")
print(movies.head())

print("\nRatings Sample:")
print(ratings.head())

print("\nUsers Sample:")
print(users.head())

# ---------- Missing Values ----------
print("\nMissing Values in Movies:")
print(movies.isnull().sum())

print("\nMissing Values in Ratings:")
print(ratings.isnull().sum())

print("\nMissing Values in Users:")
print(users.isnull().sum())

# ---------- Merge Datasets ----------
ott_data = ratings.merge(movies, on="movieId", how="inner")

print("\nMerged OTT Dataset Shape:", ott_data.shape)
print("\nMerged Dataset Sample:")
print(ott_data.head())

# ---------- Save Clean Dataset ----------
ott_data.to_csv("data/ott_merged_data.csv", index=False)
print("\nMerged dataset saved as: data/ott_merged_data.csv")

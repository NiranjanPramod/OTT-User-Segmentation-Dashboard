import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans

# ================= PATHS =================
RATINGS_PATH = "data/ratings.dat"
MOVIES_PATH = "data/movies.dat"
OUTPUT_PATH = "data/user_clusters.csv"

# ================= LOAD DATA =================
ratings = pd.read_csv(
    RATINGS_PATH,
    sep="::",
    engine="python",
    names=["userId", "movieId", "rating", "timestamp"]
)

movies = pd.read_csv(
    MOVIES_PATH,
    sep="::",
    engine="python",
    names=["movieId", "title", "genres"],
    encoding="latin-1"   # IMPORTANT FIX
)

# ================= MERGE =================
df = ratings.merge(movies, on="movieId")

# ================= FEATURE ENGINEERING =================
user_features = df.groupby("userId").agg(
    avg_rating=("rating", "mean"),
    total_movies_watched=("movieId", "count"),
    genre_diversity=("genres", lambda x: x.nunique())
).reset_index()

# ================= SCALING =================
scaler = StandardScaler()
scaled_features = scaler.fit_transform(
    user_features[["avg_rating", "total_movies_watched", "genre_diversity"]]
)

# ================= PCA =================
pca = PCA(n_components=2, random_state=42)
pca_components = pca.fit_transform(scaled_features)

user_features["PC1"] = pca_components[:, 0]
user_features["PC2"] = pca_components[:, 1]

# ================= CLUSTERING =================
kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
user_features["cluster_id"] = kmeans.fit_predict(scaled_features)

cluster_names = {
    0: "Casual Viewers",
    1: "Genre Explorers",
    2: "Power Users",
    3: "Selective Raters"
}

user_features["cluster_name"] = user_features["cluster_id"].map(cluster_names)

# ================= SAVE =================
user_features.to_csv(OUTPUT_PATH, index=False)

print("✅ user_clusters.csv generated with REAL genre_diversity, PCA & clusters")

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# ==============================
# MODULE 4: PCA VISUALIZATION
# ==============================

# Load clustered data from Module 3
DATA_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\clustered_users.csv"
df = pd.read_csv(DATA_PATH)

print("Clustered Data Loaded:", df.shape)

# ==============================
# Select Features for PCA
# ==============================
features = df[
    [
        "total_movies_watched",
        "avg_rating",
        "rating_std",
        "genre_diversity",
        "active_months",
    ]
]

# ==============================
# Feature Scaling
# ==============================
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

# ==============================
# Apply PCA (2 Components)
# ==============================
pca = PCA(n_components=2, random_state=42)
pca_components = pca.fit_transform(scaled_features)

# Add PCA columns
df["PC1"] = pca_components[:, 0]
df["PC2"] = pca_components[:, 1]

print("PCA Completed")
print("Explained Variance Ratio:", pca.explained_variance_ratio_)

# ==============================
# PCA Scatter Plot
# ==============================
plt.figure(figsize=(10, 6))

scatter = plt.scatter(
    df["PC1"],
    df["PC2"],
    c=df["cluster"],
    cmap="viridis",
    alpha=0.7
)

plt.xlabel("Principal Component 1")
plt.ylabel("Principal Component 2")
plt.title("PCA Visualization of OTT User Clusters")
plt.colorbar(scatter, label="Cluster")

plt.show()

# ==============================
# Save PCA Output
# ==============================
OUTPUT_PATH = r"C:\Users\Admin\Desktop\OTT_Project\data\pca_output.csv"
df.to_csv(OUTPUT_PATH, index=False)

print("\nModule 4 Completed ✅")
print("PCA data saved at:", OUTPUT_PATH)
# ==============================
# SAVE CLUSTER OUTPUT (FOR DASHBOARD)
# ==============================

user_features.to_csv(
    r"C:\Users\Admin\Desktop\OTT_Project\data\user_clusters.csv",
    index=False
)

print("✅ user_clusters.csv saved successfully")

import pandas as pd

# -----------------------------
# PATH
# -----------------------------
DATA_PATH = "data/user_clusters.csv"

# -----------------------------
# LOAD DATA
# -----------------------------
user_data = pd.read_csv(DATA_PATH)

# -----------------------------
# OVERALL STATS (FOR EXPLANATION)
# -----------------------------
overall_stats = {
    "total_movies_watched": user_data["total_movies_watched"].mean(),
    "avg_rating": user_data["avg_rating"].mean(),
    "genre_diversity": user_data["genre_diversity"].mean()
}

# -----------------------------
# AUTO-EXPLAIN FUNCTION
# -----------------------------
def explain_user_cluster(user_row, overall_stats):
    explanations = []

    if user_row["total_movies_watched"] > overall_stats["total_movies_watched"]:
        explanations.append("watches a high number of movies")
    else:
        explanations.append("watches movies occasionally")

    if user_row["avg_rating"] > overall_stats["avg_rating"]:
        explanations.append("is selective and gives higher ratings")
    else:
        explanations.append("gives average ratings")

    if user_row["genre_diversity"] > overall_stats["genre_diversity"]:
        explanations.append("explores multiple genres")
    else:
        explanations.append("prefers limited genres")

    explanation = (
        f"This user belongs to the **{user_row['cluster_name']}** cluster because "
        + ", ".join(explanations)
        + "."
    )

    return explanation

# -----------------------------
# RULE-BASED BUSINESS RECOMMENDATIONS
# -----------------------------
def recommend_strategy(cluster_name):
    if cluster_name == "Casual Viewers":
        return [
            "Recommend trending movies",
            "Send engagement reminders",
            "Offer short-term discounts"
        ]

    elif cluster_name == "Binge Watchers":
        return [
            "Promote premium subscription plans",
            "Recommend series and sequels",
            "Offer early access to new releases"
        ]

    elif cluster_name == "Critical Explorers":
        return [
            "Recommend critically acclaimed content",
            "Highlight ratings and reviews",
            "Suggest niche and award-winning movies"
        ]

    elif cluster_name == "Genre Loyalists":
        return [
            "Promote genre-specific collections",
            "Notify about new releases in preferred genres",
            "Create personalized genre playlists"
        ]

    else:
        return ["No recommendation available"]

# -----------------------------
# SAMPLE USER DEMO
# -----------------------------
sample_user_id = user_data["userId"].iloc[0]
sample_user = user_data[user_data["userId"] == sample_user_id].iloc[0]

# Explanation
explanation_text = explain_user_cluster(sample_user, overall_stats)

# Recommendations
business_recommendations = recommend_strategy(sample_user["cluster_name"])

# -----------------------------
# OUTPUT
# -----------------------------
print("User ID:", sample_user_id)
print("\n🔍 AUTO-EXPLANATION:")
print(explanation_text)

print("\n💼 BUSINESS RECOMMENDATIONS:")
for rec in business_recommendations:
    print("-", rec)

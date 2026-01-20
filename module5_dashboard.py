import streamlit as st
import pandas as pd
import plotly.express as px

# ==================================================
# PAGE CONFIG
# ==================================================
st.set_page_config(
    page_title="OTT User Segmentation Dashboard",
    layout="wide"
)

st.title("🎬 OTT User Segmentation & Business Intelligence Dashboard")
st.caption("Clustering, strategy simulation, churn risk & revenue estimation")

# ==================================================
# LOAD DATA
# ==================================================
DATA_PATH = "data/user_clusters.csv"
df = pd.read_csv(DATA_PATH)

# ==================================================
# KPI SECTION
# ==================================================
st.subheader("📊 Key Metrics")

c1, c2, c3 = st.columns(3)
c1.metric("Avg Movies Watched", round(df["total_movies_watched"].mean(), 2))
c2.metric("Avg Rating", round(df["avg_rating"].mean(), 2))
c3.metric("Avg Genre Diversity", round(df["genre_diversity"].mean(), 2))

# ==================================================
# PCA VISUALIZATION
# ==================================================
st.divider()
st.subheader("🧭 User Clusters (PCA Projection)")

st.plotly_chart(
    px.scatter(
        df,
        x="PC1",
        y="PC2",
        color="cluster_name",
        hover_data=["userId", "total_movies_watched", "avg_rating"],
        title="PCA‑Based User Segmentation"
    ),
    width="stretch"
)

# ==================================================
# CLUSTER SUMMARY
# ==================================================
st.divider()
st.subheader("📈 Cluster Comparison")

cluster_summary_df = (
    df.groupby("cluster_name")
    .agg(
        avg_rating=("avg_rating", "mean"),
        avg_movies_watched=("total_movies_watched", "mean"),
        avg_genre_diversity=("genre_diversity", "mean")
    )
    .reset_index()
)

st.plotly_chart(
    px.bar(
        cluster_summary_df,
        x="cluster_name",
        y=["avg_rating", "avg_movies_watched", "avg_genre_diversity"],
        barmode="group",
        title="Behavior Metrics Across Clusters"
    ),
    width="stretch"
)

# ==================================================
# CLUSTER INTERPRETATION
# ==================================================
cluster_explanations = {
    "Casual Viewers": "Occasional users with lower engagement and moderate satisfaction.",
    "Engaged Explorers": "Highly active users who explore a wide variety of genres.",
    "Quality Seekers": "Selective viewers prioritizing premium and high‑quality content.",
    "Binge Watchers": "Heavy consumers focused on long viewing sessions and franchises."
}

# ==================================================
# BUSINESS RECOMMENDATIONS
# ==================================================
business_ideas = {
    "Casual Viewers": "Promote short‑form content, reminders, and trending titles.",
    "Engaged Explorers": "Highlight new releases, discovery features, and early access.",
    "Quality Seekers": "Promote premium originals and award‑winning content.",
    "Binge Watchers": "Offer franchise bundles, autoplay, and loyalty rewards."
}

# ==================================================
# 🎯 CONTENT STRATEGY SIMULATOR
# ==================================================
st.divider()
st.subheader("🎯 Content Strategy Simulator")

strategy = st.selectbox(
    "Choose a content strategy",
    [
        "Increase Regional Content",
        "Add More Blockbusters",
        "Release Premium Originals",
        "Promote Genre Diversity"
    ]
)

def simulate_strategy(summary_df, strategy_name):
    rows = []
    for _, row in summary_df.iterrows():
        if strategy_name == "Increase Regional Content":
            score = row["avg_genre_diversity"] * 1.2
        elif strategy_name == "Add More Blockbusters":
            score = row["avg_movies_watched"] * 1.1
        elif strategy_name == "Release Premium Originals":
            score = row["avg_rating"] * 1.3
        else:
            score = row["avg_genre_diversity"] + row["avg_movies_watched"] / 10

        rows.append({
            "cluster_name": row["cluster_name"],
            "expected_engagement_score": round(score, 2)
        })
    return pd.DataFrame(rows)

strategy_df = simulate_strategy(cluster_summary_df, strategy)

st.plotly_chart(
    px.bar(
        strategy_df,
        x="cluster_name",
        y="expected_engagement_score",
        color="cluster_name",
        text_auto=True,
        title="Expected Engagement Impact per Cluster"
    ),
    width="stretch"
)

# ==================================================
# 🔁 CHURN RISK ANALYSIS
# ==================================================
st.divider()
st.subheader("🔁 Churn Risk Analysis")

def churn_score(row):
    score = 0
    if row["avg_rating"] < 3.5:
        score += 1
    if row["avg_movies_watched"] < 10:
        score += 1
    if row["avg_genre_diversity"] < 2:
        score += 1
    return "High" if score >= 2 else "Medium" if score == 1 else "Low"

cluster_summary_df["churn_risk"] = cluster_summary_df.apply(churn_score, axis=1)

st.plotly_chart(
    px.bar(
        cluster_summary_df,
        x="cluster_name",
        y="avg_movies_watched",
        color="churn_risk",
        title="Churn Risk by Cluster",
        text_auto=True
    ),
    width="stretch"
)
# ==================================================
# 💰 REVENUE OPPORTUNITY ESTIMATION
# ==================================================
st.divider()
st.subheader("💰 Revenue Opportunity Estimation")

SUBSCRIPTION_VALUE = 299
CONVERSION_FACTOR = 0.12

revenue_df = cluster_summary_df.merge(strategy_df, on="cluster_name")
revenue_df["estimated_monthly_revenue"] = (
    revenue_df["avg_movies_watched"]
    * revenue_df["expected_engagement_score"]
    * SUBSCRIPTION_VALUE
    * CONVERSION_FACTOR
).round(2)

st.plotly_chart(
    px.bar(
        revenue_df,
        x="cluster_name",
        y="estimated_monthly_revenue",
        color="cluster_name",
        text_auto=True,
        title="Estimated Monthly Revenue Opportunity (₹)"
    ),
    width="stretch"
)
# ==================================================
# 💸 WHAT‑IF PRICING SIMULATOR
# ==================================================
st.divider()
st.subheader("💸 What‑If Pricing Simulator")

BASE_PRICE = 299

new_price = st.slider(
    "Adjust Monthly Subscription Price (₹)",
    min_value=99,
    max_value=999,
    value=BASE_PRICE,
    step=50
)

pricing_df = revenue_df.copy()

pricing_df["base_price_revenue"] = (
    pricing_df["avg_movies_watched"]
    * pricing_df["expected_engagement_score"]
    * BASE_PRICE
    * CONVERSION_FACTOR
).round(2)

pricing_df["new_price_revenue"] = (
    pricing_df["avg_movies_watched"]
    * pricing_df["expected_engagement_score"]
    * new_price
    * CONVERSION_FACTOR
).round(2)

pricing_df["revenue_change"] = (
    pricing_df["new_price_revenue"]
    - pricing_df["base_price_revenue"]
).round(2)

# ========================
# VISUAL COMPARISON
# ========================
st.plotly_chart(
    px.bar(
        pricing_df,
        x="cluster_name",
        y=["base_price_revenue", "new_price_revenue"],
        barmode="group",
        title="Revenue Impact: Base Price vs Updated Price (₹)",
        labels={
            "value": "Monthly Revenue (₹)",
            "variable": "Pricing Scenario"
        },
        text_auto=True
    ),
    width="stretch"
)

# ========================
# KPI SUMMARY
# ========================
total_base = pricing_df["base_price_revenue"].sum()
total_new = pricing_df["new_price_revenue"].sum()
delta = total_new - total_base

st.metric(
    "Total Monthly Revenue Impact (₹)",
    f"₹{int(total_new):,}",
    delta=f"₹{int(delta):,}"
)

# ==================================================
# ✅ FINAL REPORT (FIXED)
# ==================================================
final_report_df = revenue_df.copy()

# 🔒 SAFE MAPPING — FIXES MISSING RECOMMENDATIONS
final_report_df["business_recommendation"] = (
    final_report_df["cluster_name"].map(business_ideas)
    .fillna("Targeted retention & personalized campaigns")
)

final_report_df["cluster_interpretation"] = (
    final_report_df["cluster_name"].map(cluster_explanations)
    .fillna("Behavioral pattern requires deeper analysis")
)

# ==================================================
# 🤖 AI SUMMARY (NOW WORKS FOR ALL CLUSTERS)
# ==================================================
def ai_summary(row):
    return (
        f"{row['cluster_name']} users watch around "
        f"{round(row['avg_movies_watched'],1)} movies with an average rating of "
        f"{round(row['avg_rating'],2)}. "
        f"Churn risk is {row['churn_risk']}. "
        f"Estimated revenue opportunity is ₹{int(row['estimated_monthly_revenue'])}. "
        f"Recommended action: {row['business_recommendation']}"
    )

final_report_df["ai_business_summary"] = final_report_df.apply(ai_summary, axis=1)

st.divider()
st.subheader("🤖 AI‑Written Business Summary per Cluster")

for _, row in final_report_df.iterrows():
    st.markdown(f"### {row['cluster_name']}")
    st.write(row["ai_business_summary"])

# ==================================================
# DOWNLOAD
# ==================================================
st.divider()
st.download_button(
    "📥 Download Cluster Business Insights (CSV)",
    final_report_df.to_csv(index=False),
    "ott_cluster_business_insights.csv",
    "text/csv"
)

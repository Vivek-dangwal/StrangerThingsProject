# stranger_things_dashboard.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from textblob import TextBlob

# --------------------------------------------------
# 1️⃣ Page Configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Stranger Things Season 5 Dashboard",
    layout="wide"
)

st.title("🎬 Stranger Things – Season 5 Analytics Dashboard")
st.markdown("A complete data analysis & visualization project based on Season 5")

# --------------------------------------------------
# 2️⃣ Create Season 5 Dataset
# --------------------------------------------------
data = {
    "Episode_Number": [1,2,3,4,5,6,7,8],
    "Title": [
        "The Crawl",
        "The Vanishing of Holly Wheeler",
        "The Turnbow Trap",
        "Sorcerer",
        "Shock Jock",
        "Escape from Camazotz",
        "The Bridge",
        "The Rightside Up"
    ],
    "Runtime_minutes": [68,72,66,83,68,75,66,128],
    "TV_Rating": ["TV-14","TV-14","TV-14","TV-14","TV-14","TV-MA","TV-14","TV-MA"],
    "Description": [
        "The party reunites in a quarantined Hawkins to investigate massive rifts.",
        "A disappearance mirrors the events of 1983, leading the group to the woods.",
        "Steve and Robin uncover a sinister plot tied to the Mind Flayer.",
        "Eleven regains her strength while confronting visions of her past.",
        "A strange radio broadcast from the Upside Down reveals Vecna’s location.",
        "A dangerous rescue mission into a nightmare dimension begins.",
        "The military and the kids unite to seal the final gate.",
        "The final battle for Hawkins ends with a devastating sacrifice."
    ]
}

df = pd.DataFrame(data)

# --------------------------------------------------
# 3️⃣ Add Volume & Sentiment
# --------------------------------------------------
df["Volume"] = ["Volume 1","Volume 1","Volume 1","Volume 1",
                "Volume 2","Volume 2","Volume 2","Volume 3"]

df["Sentiment"] = df["Description"].apply(
    lambda x: TextBlob(x).sentiment.polarity
)

# --------------------------------------------------
# 4️⃣ Sidebar Filters
# --------------------------------------------------
st.sidebar.header("🔍 Filter Options")

selected_volume = st.sidebar.multiselect(
    "Select Volume",
    df["Volume"].unique(),
    default=df["Volume"].unique()
)

selected_rating = st.sidebar.multiselect(
    "Select TV Rating",
    df["TV_Rating"].unique(),
    default=df["TV_Rating"].unique()
)

filtered_df = df[
    (df["Volume"].isin(selected_volume)) &
    (df["TV_Rating"].isin(selected_rating))
]

# --------------------------------------------------
# 5️⃣ Key Metrics
# --------------------------------------------------
st.subheader("📊 Key Insights")

col1, col2, col3 = st.columns(3)

col1.metric("⭐ Highest Runtime", 
            filtered_df.loc[filtered_df["Runtime_minutes"].idxmax(), "Title"],
            f"{filtered_df['Runtime_minutes'].max()} min")

col2.metric("🎬 Total Episodes", len(filtered_df))

col3.metric("🧠 Avg Sentiment",
            round(filtered_df["Sentiment"].mean(), 2))

st.divider()

# --------------------------------------------------
# 6️⃣ Episode Table
# --------------------------------------------------
st.subheader("📄 Episode Details")
st.dataframe(filtered_df, use_container_width=True)

# --------------------------------------------------
# 7️⃣ Runtime Chart
# --------------------------------------------------
st.subheader("⏱ Episode Runtime Comparison")

fig, ax = plt.subplots(figsize=(10,4))
ax.bar(filtered_df["Episode_Number"], filtered_df["Runtime_minutes"])
ax.set_xlabel("Episode Number")
ax.set_ylabel("Runtime (minutes)")
st.pyplot(fig)

# --------------------------------------------------
# 8️⃣ TV Rating Distribution
# --------------------------------------------------
st.subheader("📺 TV Rating Distribution")

rating_counts = filtered_df["TV_Rating"].value_counts()

fig2, ax2 = plt.subplots(figsize=(6,4))
ax2.bar(rating_counts.index, rating_counts.values)
ax2.set_xlabel("TV Rating")
ax2.set_ylabel("Episodes")
st.pyplot(fig2)

# --------------------------------------------------
# 9️⃣ Volume-wise Runtime
# --------------------------------------------------
st.subheader("📦 Total Runtime by Volume")

volume_runtime = filtered_df.groupby("Volume")["Runtime_minutes"].sum()

fig3, ax3 = plt.subplots(figsize=(6,4))
ax3.bar(volume_runtime.index, volume_runtime.values)
ax3.set_xlabel("Volume")
ax3.set_ylabel("Total Runtime (minutes)")
st.pyplot(fig3)

# --------------------------------------------------
# 🔟 Sentiment Analysis
# --------------------------------------------------
st.subheader("💭 Episode Sentiment Analysis")

fig4, ax4 = plt.subplots(figsize=(10,4))
ax4.bar(filtered_df["Episode_Number"], filtered_df["Sentiment"])
ax4.axhline(0)
ax4.set_xlabel("Episode Number")
ax4.set_ylabel("Sentiment Score (-1 to 1)")
st.pyplot(fig4)

# --------------------------------------------------
# 1️⃣1️⃣ Word Cloud
# --------------------------------------------------
st.subheader("☁ Episode Description Word Cloud")

text = " ".join(filtered_df["Description"])
wordcloud = WordCloud(
    width=800,
    height=400,
    background_color="black"
).generate(text)

fig5, ax5 = plt.subplots(figsize=(12,5))
ax5.imshow(wordcloud, interpolation="bilinear")
ax5.axis("off")
st.pyplot(fig5)

# --------------------------------------------------
# Footer
# --------------------------------------------------
st.markdown("---")
st.markdown("🚀 **Created by Vivek Dangwal** | Data Analytics Project")

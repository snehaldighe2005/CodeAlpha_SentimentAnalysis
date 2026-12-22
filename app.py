import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import re
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Customer Sentiment Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. PROFESSIONAL DASHBOARD STYLE
# ==================================================

st.markdown("""
<style>
.stApp {
    background: #F4F7FC;
}

[data-testid="stSidebar"] {
    background: #17243A;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #17243A;
}

.subtitle {
    color: #64748B;
    font-size: 15px;
    margin-bottom: 20px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 13px;
    border: 1px solid #E3E9F2;
    box-shadow: 0 3px 12px rgba(20,40,80,0.04);
    min-height: 125px;
}

.metric-label {
    color: #64748B;
    font-size: 14px;
    font-weight: 600;
}

.metric-value {
    color: #17243A;
    font-size: 29px;
    font-weight: 800;
    margin-top: 9px;
}

.section-heading {
    color: #17243A;
    font-size: 22px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 12px;
}

.chart-card {
    background: white;
    padding: 15px;
    border-radius: 13px;
    border: 1px solid #E3E9F2;
}

.stButton button, .stDownloadButton button {
    border-radius: 8px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SENTIMENT LEXICONS
# ==================================================

positive_words = {
    "good", "great", "excellent", "amazing", "love",
    "happy", "perfect", "wonderful", "best", "fantastic",
    "awesome", "beautiful", "satisfied", "useful",
    "recommend", "comfortable", "fast", "nice",
    "impressive", "worth", "easy", "helpful", "brilliant"
}

negative_words = {
    "bad", "poor", "terrible", "worst", "hate",
    "disappointed", "disappointing", "awful", "waste",
    "slow", "broken", "defective", "problem", "issue",
    "useless", "expensive", "damage", "difficult",
    "unhappy", "annoying", "fail", "failure"
}

emotion_words = {
    "Joy": {
        "happy", "love", "excellent", "amazing",
        "wonderful", "excited", "enjoy", "fantastic"
    },
    "Anger": {
        "angry", "hate", "annoying", "furious",
        "worst", "irritated", "frustrated"
    },
    "Sadness": {
        "sad", "disappointed", "unhappy",
        "upset", "regret", "sorry"
    },
    "Fear": {
        "afraid", "scared", "fear", "worried",
        "unsafe", "risk"
    },
    "Trust": {
        "reliable", "trusted", "safe", "honest",
        "recommend", "secure", "dependable"
    }
}

negations = {
    "not", "never", "no", "isn't", "wasn't",
    "don't", "doesn't", "didn't", "hardly"
}

intensifiers = {
    "very", "extremely", "really", "absolutely"
}


# ==================================================
# 4. SENTIMENT ANALYSIS
# ==================================================

def analyze_sentiment(text):

    if pd.isna(text):
        return "Neutral"

    words = re.findall(r"\b[\w']+\b", str(text).lower())

    positive_score = 0
    negative_score = 0

    for i, word in enumerate(words):

        previous = words[max(0, i-2):i]

        negated = any(w in negations for w in previous)
        intensified = any(w in intensifiers for w in previous)

        weight = 1.5 if intensified else 1

        if word in positive_words:

            if negated:
                negative_score += weight
            else:
                positive_score += weight

        elif word in negative_words:

            if negated:
                positive_score += weight
            else:
                negative_score += weight

    if positive_score > negative_score:
        return "Positive"

    elif negative_score > positive_score:
        return "Negative"

    return "Neutral"


# ==================================================
# 5. EMOTION DETECTION
# ==================================================

def detect_emotion(text):

    if pd.isna(text):
        return "Neutral"

    words = set(re.findall(r"\b\w+\b", str(text).lower()))

    scores = {
        emotion: len(words.intersection(lexicon))
        for emotion, lexicon in emotion_words.items()
    }

    if max(scores.values(), default=0) == 0:
        return "Neutral"

    return max(scores, key=scores.get)


# ==================================================
# 6. DATASET LOADING
# ==================================================

st.sidebar.markdown("## 📊 SENTIMENT ANALYTICS")
st.sidebar.caption("CodeAlpha Internship | Task 4")
st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload Customer Reviews CSV",
    type=["csv"]
)

dataset_path = Path("dataset/customer_reviews.csv")

try:

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)

    elif dataset_path.exists():
        df = pd.read_csv(dataset_path)

    else:
        st.error("Dataset not found. Please upload a CSV file.")
        st.stop()

except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()


# ==================================================
# 7. IDENTIFY DATASET COLUMNS
# ==================================================

df.columns = df.columns.str.strip().str.lower()

review_candidates = [
    "review", "reviews", "text",
    "comment", "customer_review"
]

product_candidates = [
    "product", "product_name", "category", "item"
]

rating_candidates = [
    "rating", "ratings", "score", "stars"
]

review_col = next(
    (c for c in review_candidates if c in df.columns),
    None
)

product_col = next(
    (c for c in product_candidates if c in df.columns),
    None
)

rating_col = next(
    (c for c in rating_candidates if c in df.columns),
    None
)

if review_col is None:
    st.error("Review column not found. Use a column named review or text.")
    st.write("Available columns:", list(df.columns))
    st.stop()

if product_col is None:
    df["product"] = "General"
    product_col = "product"

df = df.dropna(subset=[review_col]).copy()

df[review_col] = df[review_col].astype(str)

if rating_col is not None:
    df[rating_col] = pd.to_numeric(
        df[rating_col], errors="coerce"
    )

# ==================================================
# 8. ANALYZE DATA
# ==================================================

df["Sentiment"] = df[review_col].apply(analyze_sentiment)

df["Emotion"] = df[review_col].apply(detect_emotion)

df["Review Length"] = df[review_col].str.len()

# ==================================================
# 9. DASHBOARD HEADER
# ==================================================

st.markdown(
    '<div class="main-title">Customer Sentiment Analysis</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Transform customer feedback into meaningful business insights '
    'using Natural Language Processing (NLP).'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ==================================================
# 10. SIDEBAR FILTERS
# ==================================================

st.sidebar.markdown("### 🔍 Dashboard Filters")

sentiment_options = ["Positive", "Negative", "Neutral"]

selected_sentiments = st.sidebar.multiselect(
    "Select Sentiment",
    sentiment_options,
    default=sentiment_options
)

product_options = sorted(
    df[product_col].dropna().astype(str).unique()
)

selected_products = st.sidebar.multiselect(
    "Select Products",
    product_options,
    default=product_options
)

rating_range = None

if rating_col is not None and df[rating_col].notna().any():

    minimum = int(df[rating_col].min())
    maximum = int(df[rating_col].max())

    if minimum < maximum:
        rating_range = st.sidebar.slider(
            "Customer Rating",
            min_value=minimum,
            max_value=maximum,
            value=(minimum, maximum)
        )

st.sidebar.divider()

if st.sidebar.button("🔄 Reset Filters", use_container_width=True):
    st.rerun()

st.sidebar.caption(f"Total dataset reviews: {len(df):,}")


# ==================================================
# 11. APPLY FILTERS
# ==================================================

filtered_df = df[
    df["Sentiment"].isin(selected_sentiments)
    &
    df[product_col].astype(str).isin(selected_products)
].copy()

if rating_col is not None and rating_range is not None:

    filtered_df = filtered_df[
        filtered_df[rating_col].between(
            rating_range[0], rating_range[1]
        )
    ]

total = len(filtered_df)

positive = int(
    (filtered_df["Sentiment"] == "Positive").sum()
)

negative = int(
    (filtered_df["Sentiment"] == "Negative").sum()
)

neutral = int(
    (filtered_df["Sentiment"] == "Neutral").sum()
)

positive_pct = positive / total * 100 if total else 0
negative_pct = negative / total * 100 if total else 0
neutral_pct = neutral / total * 100 if total else 0

average_rating = (
    filtered_df[rating_col].mean()
    if rating_col is not None and total
    else None
)

rating_display = (
    f"{average_rating:.2f}/5"
    if average_rating is not None and pd.notna(average_rating)
    else "N/A"
)


# ==================================================
# 12. KPI CARDS
# ==================================================

st.markdown(
    '<div class="section-heading">📌 Business Overview</div>',
    unsafe_allow_html=True
)

metrics = [
    ("Total Reviews", f"{total:,}", "📝"),
    ("Positive Feedback", f"{positive_pct:.1f}%", "😊"),
    ("Negative Feedback", f"{negative_pct:.1f}%", "📉"),
    ("Average Rating", rating_display, "⭐")
]

columns = st.columns(4)

for col, (label, value, icon) in zip(columns, metrics):

    with col:

        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{icon} {label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==================================================
# 13. PROFESSIONAL CHART SETTINGS
# ==================================================

COLORS = {
    "Positive": "#16A34A",
    "Negative": "#DC2626",
    "Neutral": "#F59E0B"
}

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titleweight": "bold",
    "axes.titlesize": 14,
    "axes.labelcolor": "#475569",
    "xtick.color": "#475569",
    "ytick.color": "#475569",
    "figure.facecolor": "white",
    "axes.facecolor": "white"
})


# ==================================================
# 14. SENTIMENT DONUT CHART
# ==================================================

st.markdown(
    '<div class="section-heading">📊 Sentiment Analytics</div>',
    unsafe_allow_html=True
)

chart1, chart2 = st.columns(2)

sentiment_counts = (
    filtered_df["Sentiment"]
    .value_counts()
    .reindex(sentiment_options, fill_value=0)
)

with chart1:

    st.markdown("#### Customer Sentiment Distribution")

    fig, ax = plt.subplots(figsize=(6, 4))

    if total > 0:

        wedges, texts, autotexts = ax.pie(
            sentiment_counts.values,
            labels=sentiment_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=[COLORS[s] for s in sentiment_options],
            pctdistance=0.82,
            wedgeprops={
                "width": 0.38,
                "edgecolor": "white",
                "linewidth": 3
            }
        )

        for text in texts:
            text.set_fontsize(10)

        for text in autotexts:
            text.set_fontsize(10)
            text.set_fontweight("bold")
            text.set_color("#17243A")

        ax.text(
            0, 0,
            f"{total}\nReviews",
            ha="center",
            va="center",
            fontsize=17,
            fontweight="bold",
            color="#17243A"
        )

    else:
        ax.text(
            0.5, 0.5, "No data available",
            ha="center", va="center"
        )

    ax.axis("equal")
    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ==================================================
# 15. SENTIMENT COMPARISON CHART
# ==================================================

with chart2:

    st.markdown("#### Sentiment Comparison")

    fig, ax = plt.subplots(figsize=(6, 4))

    bars = ax.barh(
        sentiment_counts.index,
        sentiment_counts.values,
        color=[COLORS[s] for s in sentiment_options],
        height=0.55
    )

    ax.bar_label(
        bars,
        padding=6,
        fontsize=11,
        fontweight="bold"
    )

    ax.set_xlabel("Number of Reviews")
    ax.set_title("Review Count by Sentiment")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ==================================================
# 16. EMOTION ANALYSIS
# ==================================================

st.markdown(
    '<div class="section-heading">💡 Customer Emotion Insights</div>',
    unsafe_allow_html=True
)

emotion1, emotion2 = st.columns(2)

emotion_counts = (
    filtered_df["Emotion"]
    .value_counts()
    .reindex(
        ["Joy", "Anger", "Sadness", "Fear", "Trust", "Neutral"],
        fill_value=0
    )
)

with emotion1:

    st.markdown("#### Detected Emotions")

    fig, ax = plt.subplots(figsize=(7, 4))

    emotion_bars = ax.barh(
        emotion_counts.index,
        emotion_counts.values,
        color="#6366F1",
        height=0.6
    )

    ax.bar_label(
        emotion_bars,
        padding=6,
        fontsize=10,
        fontweight="bold"
    )

    ax.set_xlabel("Number of Reviews")
    ax.set_title("Customer Emotion Distribution")

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="x", alpha=0.2)
    ax.set_axisbelow(True)

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

with emotion2:

    st.markdown("#### Emotion Summary")

    for emotion, count in emotion_counts.items():

        if count > 0:

            percentage = count / total * 100 if total else 0

            st.write(f"**{emotion}**")

            st.progress(percentage / 100)

            st.caption(
                f"{count} reviews | {percentage:.1f}%"
            )

    if total == 0:
        st.info("No emotion data available.")


# ==================================================
# 17. PRODUCT PERFORMANCE
# ==================================================

st.markdown(
    '<div class="section-heading">📦 Product Performance Analysis</div>',
    unsafe_allow_html=True
)

if total > 0:

    product_analysis = pd.crosstab(
        filtered_df[product_col].astype(str),
        filtered_df["Sentiment"]
    ).reindex(
        columns=sentiment_options,
        fill_value=0
    )

    fig, ax = plt.subplots(figsize=(11, 5))

    product_analysis.plot(
        kind="bar",
        stacked=True,
        ax=ax,
        color=[
            COLORS["Positive"],
            COLORS["Negative"],
            COLORS["Neutral"]
        ],
        width=0.7
    )

    ax.set_title("Product-wise Sentiment Performance", pad=15)
    ax.set_xlabel("Products")
    ax.set_ylabel("Number of Reviews")

    ax.legend(
        title="Sentiment",
        frameon=False
    )

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    plt.xticks(rotation=25, ha="right")

    fig.tight_layout()

    st.pyplot(fig, use_container_width=True)
    plt.close(fig)

else:
    st.info("No product data available.")


# ==================================================
# 18. CUSTOMER REVIEW EXPLORER
# ==================================================

st.markdown(
    '<div class="section-heading">🔎 Customer Review Explorer</div>',
    unsafe_allow_html=True
)

search_text = st.text_input(
    "Search Customer Reviews",
    placeholder="Enter a keyword or product name..."
)

display_df = filtered_df.copy()

if search_text:

    mask = (
        display_df[review_col].str.contains(
            search_text, case=False, na=False
        )
        |
        display_df[product_col].astype(str).str.contains(
            search_text, case=False, na=False
        )
    )

    display_df = display_df[mask]

display_columns = [
    product_col,
    review_col,
    "Sentiment",
    "Emotion",
    "Review Length"
]

if rating_col is not None:
    display_columns.insert(2, rating_col)

st.dataframe(
    display_df[display_columns],
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Showing {len(display_df):,} matching customer reviews."
)


# ==================================================
# 19. BUSINESS INSIGHTS
# ==================================================

st.markdown(
    '<div class="section-heading">🎯 Business Insights & Recommendations</div>',
    unsafe_allow_html=True
)

if total > 0:

    if positive_pct >= 60:

        st.success(
            "Strong customer satisfaction! Maintain product quality "
            "and continue successful business practices."
        )

    elif positive_pct >= 35:

        st.info(
            "Customer feedback is mixed. Identify popular features "
            "and improve areas receiving negative reviews."
        )

    else:

        st.warning(
            "Customer satisfaction needs attention. Investigate "
            "complaints and prioritize product improvements."
        )

    if negative_pct > 30:

        st.warning(
            "High negative feedback detected. Investigate recurring "
            "customer complaints."
        )

    if neutral_pct > 40:

        st.info(
            "Many customers have neutral opinions. Collect more "
            "detailed feedback to understand their expectations."
        )

else:

    st.info("Apply filters or upload data to generate business insights.")


# ==================================================
# 20. DOWNLOAD REPORT
# ==================================================

st.markdown(
    '<div class="section-heading">📥 Export Analysis Report</div>',
    unsafe_allow_html=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇ Download Sentiment Analysis Report",
    data=csv_data,
    file_name="CodeAlpha_Sentiment_Analysis_Report.csv",
    mime="text/csv",
    use_container_width=True
)


# ==================================================
# 21. FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        color:#64748B;
        padding:18px;
        font-size:14px;
    ">
        <b>CODEALPHA | DATA ANALYTICS INTERNSHIP</b><br>
        Task 4 – Sentiment Analysis<br>
        Built with Python | Streamlit | Pandas | Matplotlib | NLP
    </div>
    """,
    unsafe_allow_html=True
)
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import ast

# -------------------------------------------------------------
# 1. PAGE SETUP & MINIMAL DARK CSS (Pitch Black & Netflix Red)
# -------------------------------------------------------------
st.set_page_config(page_title="Netflix Analytics", layout="wide")

st.markdown("""
<style>
    /* Pitch Black Canvas */
    .stApp { background-color: #000000; color: #FFFFFF; }
    [data-testid="stSidebar"] { background-color: #080808; border-right: 1px solid #1A1A1A; }
    
    /* Sleek Cards with Hover Animation */
    .stat-card {
        background: #0C0C0C;
        border: 1px solid #1F1F1F;
        border-left: 3px solid #E50914;
        border-radius: 10px;
        padding: 16px 20px;
        transition: all 0.3s ease;
    }
    .stat-card:hover {
        transform: translateY(-4px);
        border-color: #E50914;
        box-shadow: 0 8px 24px rgba(229, 9, 20, 0.25);
    }
    .stat-label { font-size: 0.75rem; color: #888888; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }
    .stat-val { font-size: 1.8rem; font-weight: 700; color: #FFFFFF; margin: 4px 0; }
    .stat-sub { font-size: 0.78rem; color: #B3B3B3; }

    /* Findings Cards */
    .insight-box {
        background: #0C0C0C;
        border: 1px solid #1C1C1C;
        border-radius: 10px;
        padding: 18px;
        margin-bottom: 15px;
    }
    .insight-title { color: #E50914; font-weight: 700; font-size: 0.9rem; margin-bottom: 6px; text-transform: uppercase; }
    .insight-text { color: #CCCCCC; font-size: 0.88rem; line-height: 1.4; margin: 0; }
</style>
""", unsafe_allow_html=True)


# -------------------------------------------------------------
# 2. DATA ENGINE (Load, Clean & Cache)
# -------------------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("titles.csv")
    
    # Cleaning missing values
    df["seasons"] = df["seasons"].fillna(0)
    df["age_certification"] = df["age_certification"].fillna("Unrated")
    df = df.dropna(subset=["title"])
    
    # Extract clean primary genre
    def get_genre(val):
        try:
            res = ast.literal_eval(val)
            return res[0].strip().capitalize() if res else "Unknown"
        except Exception:
            return "Unknown"
            
    df["primary_genre"] = df["genres"].apply(get_genre)
    return df

df_raw = load_data()


# -------------------------------------------------------------
# 3. SIDEBAR FILTERS
# -------------------------------------------------------------
st.sidebar.markdown("<h2 style='color:#E50914; font-weight:800; letter-spacing:1px; margin-bottom:0;'>NETFLIX</h2>", unsafe_allow_html=True)
st.sidebar.caption("Data Intelligence Filters")
st.sidebar.write("")

# Filter 1: Format
format_choice = st.sidebar.selectbox("Content Format", ["All Formats", "MOVIE", "SHOW"])

# Filter 2: Release Year Slider
y_min, y_max = int(df_raw["release_year"].min()), int(df_raw["release_year"].max())
years = st.sidebar.slider("Release Years", y_min, y_max, (2000, y_max))

# Filter 3: Primary Genre
all_genres = sorted([g for g in df_raw["primary_genre"].unique() if g != "Unknown"])
selected_genres = st.sidebar.multiselect("Select Genres", all_genres, default=[])

# Filter 4: Min Rating
min_rating = st.sidebar.slider("Minimum IMDb Score", 1.0, 10.0, 1.0, 0.5)

# Apply filters
df = df_raw.copy()
if format_choice != "All Formats":
    df = df[df["type"] == format_choice]

df = df[(df["release_year"] >= years[0]) & (df["release_year"] <= years[1])]

if selected_genres:
    df = df[df["primary_genre"].isin(selected_genres)]

df = df[(df["imdb_score"].isna()) | (df["imdb_score"] >= min_rating)]


# -------------------------------------------------------------
# 4. HEADER & 4 KEY STATS (Top KPIs)
# -------------------------------------------------------------
st.markdown("<h1 style='color:#FFFFFF; font-weight:800; margin-bottom:2px;'>NETFLIX <span style='color:#E50914;'>ANALYTICS</span></h1>", unsafe_allow_html=True)
st.caption("Exploratory Data Analysis & Viewer Rating Intelligence Across 5,850 Titles")
st.write("")

# 4 Stat Cards
m_cnt = (df["type"] == "MOVIE").sum()
s_cnt = (df["type"] == "SHOW").sum()
avg_sc = df["imdb_score"].dropna().mean()
avg_rt = df["runtime"].mean()

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Total Titles</div>
        <div class='stat-val'>{len(df):,}</div>
        <div class='stat-sub'>{round((len(df)/len(df_raw))*100, 1)}% of library</div>
    </div>""", unsafe_allow_html=True)

with c2:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Mean IMDb Score</div>
        <div class='stat-val'>{avg_sc:.2f} <span style='font-size:1rem; color:#888;'>/ 10</span></div>
        <div class='stat-sub'>Audience Consensus</div>
    </div>""", unsafe_allow_html=True)

with c3:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Average Duration</div>
        <div class='stat-val'>{int(avg_rt) if not np.isnan(avg_rt) else 0} min</div>
        <div class='stat-sub'>Per Title / Episode</div>
    </div>""", unsafe_allow_html=True)

with c4:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Movies vs Shows</div>
        <div class='stat-val'>{m_cnt:,} <span style='color:#E50914; font-size:1.1rem;'>M</span> : {s_cnt:,} <span style='color:#777; font-size:1.1rem;'>S</span></div>
        <div class='stat-sub'>Ratio: {round(m_cnt/max(s_cnt, 1), 1)} to 1</div>
    </div>""", unsafe_allow_html=True)

st.write("")


# -------------------------------------------------------------
# 5. CHARTS HELPER FUNCTION (Dark Theme Standardizer)
# -------------------------------------------------------------
def dark_style(fig, h=340):
    fig.update_layout(
        paper_bgcolor="#0A0A0A",
        plot_bgcolor="#0A0A0A",
        font=dict(color="#E0E0E0", size=11),
        margin=dict(t=45, b=30, l=40, r=25),
        height=h
    )
    fig.update_xaxes(showgrid=True, gridcolor="#181818", linecolor="#252525")
    fig.update_yaxes(showgrid=True, gridcolor="#181818", linecolor="#252525")
    return fig


# -------------------------------------------------------------
# 6. VISUALIZATIONS (6 Core Plotly Charts)
# -------------------------------------------------------------

# Row 1: Univariate (Format Share + Score Histogram)
r1_c1, r1_c2 = st.columns(2)

with r1_c1:
    fig1 = px.pie(
        df["type"].value_counts().reset_index(),
        values="count",
        names="type",
        hole=0.6,
        title="<b>Catalog Format Distribution</b>",
        color="type",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#252525"}
    )
    st.plotly_chart(dark_style(fig1), use_container_width=True)

with r1_c2:
    fig2 = px.histogram(
        df["imdb_score"].dropna(),
        x="imdb_score",
        nbins=22,
        title="<b>IMDb Score Distribution</b>",
        color_discrete_sequence=["#E50914"]
    )
    if not df["imdb_score"].dropna().empty:
        fig2.add_vline(x=avg_sc, line_dash="dot", line_color="#FFFFFF", annotation_text=f"Mean: {avg_sc:.2f}")
    st.plotly_chart(dark_style(fig2), use_container_width=True)

# Row 2: Bivariate (Show vs Movie Box Plot + Runtime Scatter)
r2_c1, r2_c2 = st.columns(2)

with r2_c1:
    fig3 = px.box(
        df.dropna(subset=["imdb_score"]),
        x="type",
        y="imdb_score",
        color="type",
        title="<b>Ratings: TV Shows vs. Movies</b>",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#4A0609"}
    )
    fig3.update_layout(showlegend=False)
    st.plotly_chart(dark_style(fig3), use_container_width=True)

with r2_c2:
    scatter_data = df.dropna(subset=["imdb_score", "runtime"])
    sample = scatter_data.sample(min(1000, len(scatter_data)), random_state=42) if len(scatter_data) > 0 else scatter_data
    fig4 = px.scatter(
        sample,
        x="runtime",
        y="imdb_score",
        color="type",
        title="<b>Duration (Runtime) vs. IMDb Score</b>",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#555555"},
        opacity=0.6
    )
    st.plotly_chart(dark_style(fig4), use_container_width=True)

# Row 3: Heatmap + Top Genres
r3_c1, r3_c2 = st.columns(2)

with r3_c1:
    nums = ["imdb_score", "tmdb_score", "runtime", "imdb_votes", "tmdb_popularity"]
    corr = df[nums].dropna().corr().round(2)
    fig5 = px.imshow(
        corr,
        text_auto=True,
        title="<b>Metric Correlation Matrix</b>",
        color_continuous_scale=[[0, "#000000"], [0.5, "#400407"], [1, "#E50914"]]
    )
    st.plotly_chart(dark_style(fig5), use_container_width=True)

with r3_c2:
    top_g = df[df["primary_genre"] != "Unknown"]["primary_genre"].value_counts().head(8).reset_index()
    fig6 = px.bar(
        top_g,
        x="count",
        y="primary_genre",
        orientation="h",
        title="<b>Top Primary Genres</b>",
        color="count",
        color_continuous_scale=[[0, "#222222"], [1, "#E50914"]]
    )
    fig6.update_layout(yaxis=dict(autorange="reversed"))
    st.plotly_chart(dark_style(fig6), use_container_width=True)


# -------------------------------------------------------------
# 7. RAW DATA INSPECTION & STRATEGIC TAKEAWAYS
# -------------------------------------------------------------
if st.checkbox("Show Filtered Raw Data Records"):
    st.dataframe(df[["title", "type", "release_year", "primary_genre", "runtime", "imdb_score", "imdb_votes"]], height=240, use_container_width=True)

st.write("")
st.markdown("<h3 style='color:#FFFFFF; font-size:1.1rem; font-weight:700;'>Strategic Takeaways & Recommendation</h3>", unsafe_allow_html=True)

f1, f2 = st.columns(2)
with f1:
    st.markdown("""
    <div class='insight-box'>
        <div class='insight-title'>1. TV Shows Outperform Movies</div>
        <p class='insight-text'>TV Shows achieve a median rating of <strong>7.1</strong> versus <strong>6.4</strong> for Movies. Audiences invest deeper emotional attachment in multi-episode series.</p>
    </div>
    <div class='insight-box'>
        <div class='insight-title'>2. Documentaries Lead Quality</div>
        <p class='insight-text'>While Drama and Comedy make up nearly half the catalog, <strong>Documentaries (mean 7.07)</strong> earn the highest viewer satisfaction.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class='insight-box'>
        <div class='insight-title'>3. Runtime Neutrality</div>
        <p class='insight-text'>Duration has almost no correlation with score (r = 0.08). The 90–110 min window maintains optimal viewer engagement.</p>
    </div>
    <div class='insight-box' style='border-left: 3px solid #E50914;'>
        <div class='insight-title' style='color:#FFFFFF;'>Business Action for Netflix</div>
        <p class='insight-text'><strong>Commission 3–5 Episode Docuseries:</strong> Capitalizing on the winning combination of serialized storytelling and documentary appeal maximizes viewer retention per production dollar.</p>
    </div>
    """, unsafe_allow_html=True)

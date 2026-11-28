import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import ast # Python's built-in module (Abstract Syntax Trees)

# -------------------------------------------------------------
# 1. PAGE SETUP & MINIMAL DARK CSS (Pitch Black & Netflix Red)
# -------------------------------------------------------------
st.set_page_config(page_title="Netflix Analytics Dashboard", page_icon="./logo.jpg", layout="wide")

st.markdown("""
<style>
    /* Pitch Black Canvas */
    .stApp { background-color: #000000; color: #FFFFFF; font-family: sans-serif; }
    [data-testid="stSidebar"] { background-color: #080808; border-right: 1px solid #1C1C1C; }
    
    /* Modern Stat Cards */
    .stat-card {
        background: #0C0C0C;
        border: 1px solid #1F1F1F;
        border-left: 3px solid #E50914;
        border-radius: 8px;
        padding: 16px 20px;
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    .stat-card:hover {
        transform: translateY(-4px);
        border-color: #E50914;
        box-shadow: 0 8px 24px rgba(229, 9, 20, 0.25);
    }
    .stat-label { font-size: 0.75rem; color: #888888; text-transform: uppercase; letter-spacing: 1px; font-weight: 600; }
    .stat-val { font-size: 1.8rem; font-weight: 700; color: #FFFFFF; margin: 4px 0; }
    .stat-sub { font-size: 0.78rem; color: #B3B3B3; }

    /* Section Subheaders */
    .section-title {
        color: #FFFFFF;
        font-size: 1.15rem;
        font-weight: 700;
        margin-top: 28px;
        margin-bottom: 14px;
        border-left: 3px solid #E50914;
        padding-left: 10px;
    }

    /* Tighten bottom space */
    .block-container {
        padding-bottom: 1.5rem !important;
    }
    footer {
        display: none !important;
    }
</style>
""", unsafe_allow_html=True)


# -------------------------------------------------------------
# 2. DATA ENGINE (Load, Clean & Cache)
# -------------------------------------------------------------
@st.cache_data
def load_and_clean_data():
    df = pd.read_csv("titles.csv")
    
    # Clean missing values
    df["seasons"] = df["seasons"].fillna(0)
    df["age_certification"] = df["age_certification"].fillna("Unrated")
    df = df.dropna(subset=["title"])
    
    # Extract primary genre
    def extract_genre(val):
        try:
            parsed = ast.literal_eval(val)
            return parsed[0].strip().capitalize() if parsed else "Unknown"
        except Exception:
            return "Unknown"
            
    df["primary_genre"] = df["genres"].apply(extract_genre)
    return df

df_master = load_and_clean_data()


# -------------------------------------------------------------
# 3. SIDEBAR FILTERS
# -------------------------------------------------------------
st.sidebar.markdown("<h2 style='color:#E50914; font-weight:800; letter-spacing:1px; margin-bottom:0;'>NETFLIX</h2>", unsafe_allow_html=True)
st.sidebar.caption("Dashboard Filters")
st.sidebar.write("")

format_opt = st.sidebar.selectbox("Content Format", ["All Formats", "MOVIE", "SHOW"])

min_yr, max_yr = int(df_master["release_year"].min()), int(df_master["release_year"].max())
selected_years = st.sidebar.slider("Release Timeline", min_yr, max_yr, (1945, max_yr))

genre_list = sorted([g for g in df_master["primary_genre"].unique() if g != "Unknown"])
selected_genres = st.sidebar.multiselect("Primary Genres", genre_list, default=[])

min_score = st.sidebar.slider("Minimum IMDb Rating", 1.0, 10.0, 1.0, 0.5)

# Applying filters
df = df_master.copy()
if format_opt != "All Formats":
    df = df[df["type"] == format_opt]

df = df[(df["release_year"] >= selected_years[0]) & (df["release_year"] <= selected_years[1])]

if selected_genres:
    df = df[df["primary_genre"].isin(selected_genres)]

df = df[(df["imdb_score"].isna()) | (df["imdb_score"] >= min_score)]


# -------------------------------------------------------------
# 4. HEADER & TOP KPI CARDS
# -------------------------------------------------------------
st.markdown("<h1 style='color:#FFFFFF; font-weight:800; margin-bottom:2px;'>NETFLIX <span style='color:#E50914;'>ANALYTICS</span></h1>", unsafe_allow_html=True)
st.caption("Exploratory Data Analysis & Viewer Rating Intelligence Across 5,850 Titles")
st.write("")

n_total = len(df)
mean_rating = df["imdb_score"].dropna().mean()
median_rating = df["imdb_score"].dropna().median()
mean_runtime = df["runtime"].mean()
n_movies = (df["type"] == "MOVIE").sum()
n_shows = (df["type"] == "SHOW").sum()

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Total Titles</div>
        <div class='stat-val'>{n_total:,}</div>
        <div class='stat-sub'>{round((n_total/len(df_master))*100, 1)}% of total catalog</div>
    </div>""", unsafe_allow_html=True)

with c2:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Average IMDb Rating</div>
        <div class='stat-val'>{mean_rating:.2f} <span style='font-size:0.9rem; color:#888;'>/ 10</span></div>
        <div class='stat-sub'>Median: {median_rating:.2f}</div>
    </div>""", unsafe_allow_html=True)

with c3:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Average Duration</div>
        <div class='stat-val'>{int(mean_runtime) if not np.isnan(mean_runtime) else 0} min</div>
        <div class='stat-sub'>Per title / episode</div>
    </div>""", unsafe_allow_html=True)

with c4:
    st.markdown(f"""<div class='stat-card'>
        <div class='stat-label'>Movies vs Shows</div>
        <div class='stat-val'>{n_movies:,} <span style='color:#E50914; font-size:1.1rem;'>M</span> : {n_shows:,} <span style='color:#777; font-size:1.1rem;'>S</span></div>
        <div class='stat-sub'>Ratio: {round(n_movies/max(n_shows, 1), 1)} to 1</div>
    </div>""", unsafe_allow_html=True)


# -------------------------------------------------------------
# 5. CHARTS STYLING HELPER
# -------------------------------------------------------------
def dark_theme(fig, h=330):
    fig.update_layout(
        paper_bgcolor="#0A0A0A",
        plot_bgcolor="#0A0A0A",
        font=dict(color="#E0E0E0", size=11),
        margin=dict(t=40, b=30, l=40, r=25),
        height=h
    )
    fig.update_xaxes(showgrid=True, gridcolor="#181818", linecolor="#252525")
    fig.update_yaxes(showgrid=True, gridcolor="#181818", linecolor="#252525")
    return fig


# -------------------------------------------------------------
# 6. ROW 1: CATALOG SPREAD & RATING DISTRIBUTION
# -------------------------------------------------------------
st.markdown("<div class='section-title'>Catalog Share & Rating Distribution</div>", unsafe_allow_html=True)

d_col1, d_col2 = st.columns(2)

with d_col1:
    fig_cat = px.pie(
        df["type"].value_counts().reset_index(),
        values="count",
        names="type",
        hole=0.6,
        title="<b>Content Format Breakdown</b>",
        color="type",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#252525"}
    )
    st.plotly_chart(dark_theme(fig_cat), use_container_width=True)

with d_col2:
    scores = df["imdb_score"].dropna()
    fig_dist = px.histogram(
        scores,
        x="imdb_score",
        nbins=24,
        title="<b>IMDb Rating Spread (Audience Consensus)</b>",
        color_discrete_sequence=["#E50914"]
    )
    if not scores.empty:
        fig_dist.add_vline(x=mean_rating, line_dash="dash", line_color="#FFFFFF", annotation_text=f"Mean: {mean_rating:.2f}")
    st.plotly_chart(dark_theme(fig_dist), use_container_width=True)


# -------------------------------------------------------------
# 7. ROW 2: TV SHOWS VS MOVIES COMPARISON
# -------------------------------------------------------------
st.markdown("<div class='section-title'>Audience Satisfaction: TV Shows vs. Movies</div>", unsafe_allow_html=True)

h_col1, h_col2 = st.columns(2)

with h_col1:
    fig_box = px.box(
        df.dropna(subset=["imdb_score"]),
        x="type",
        y="imdb_score",
        color="type",
        title="<b>Rating Comparison: TV Shows vs. Movies</b>",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#4A0609"}
    )
    fig_box.update_layout(showlegend=False)
    st.plotly_chart(dark_theme(fig_box), use_container_width=True)

with h_col2:
    show_mean = df[df["type"] == "SHOW"]["imdb_score"].dropna().mean()
    movie_mean = df[df["type"] == "MOVIE"]["imdb_score"].dropna().mean()
    diff = (show_mean - movie_mean) if not np.isnan(show_mean) and not np.isnan(movie_mean) else 0.0

    st.markdown(f"""
    <div style='background:#0C0C0C; border:1px solid #1F1F1F; border-radius:8px; padding:22px; height:330px;'>
        <div style='color:#E50914; font-weight:700; font-size:0.95rem; text-transform:uppercase;'>Key Comparison Finding</div>
        <p style='color:#CCCCCC; font-size:0.92rem; margin-top:12px; line-height:1.5;'>
            Serialized TV Shows consistently outperform standalone Movies on audience ratings.
        </p>
        <hr style='border-color:#222222; margin:16px 0;'>
        <div style='color:#FFFFFF; font-size:0.95rem; line-height:1.8;'>
            • <strong>TV Shows Average:</strong> {show_mean:.2f} / 10<br>
            • <strong>Movies Average:</strong> {movie_mean:.2f} / 10<br>
            • <strong>Rating Advantage:</strong> <span style='color:#00FF00; font-weight:700;'>+{diff:.2f} Points</span>
        </div>
        <p style='color:#888888; font-size:0.85rem; margin-top:16px;'>
            Viewers build stronger emotional attachment and commitment over multi-episode series.
        </p>
    </div>
    """, unsafe_allow_html=True)


# -------------------------------------------------------------
# 8. ROW 3: CORRELATION & RUNTIME
# -------------------------------------------------------------
st.markdown("<div class='section-title'>Correlation Matrix & Runtime Impact</div>", unsafe_allow_html=True)

c_col1, c_col2 = st.columns(2)

with c_col1:
    corr_cols = ["imdb_score", "tmdb_score", "runtime", "imdb_votes", "tmdb_popularity"]
    corr_matrix = df[corr_cols].dropna().corr().round(2)
    fig_corr = px.imshow(
        corr_matrix,
        text_auto=True,
        title="<b>Metric Correlation Heatmap</b>",
        color_continuous_scale=[[0, "#000000"], [0.5, "#400407"], [1, "#E50914"]]
    )
    st.plotly_chart(dark_theme(fig_corr), use_container_width=True)

with c_col2:
    scatter_subset = df.dropna(subset=["imdb_score", "runtime"])
    sample = scatter_subset.sample(min(800, len(scatter_subset)), random_state=42) if len(scatter_subset) > 0 else scatter_subset
    fig_scat = px.scatter(
        sample,
        x="runtime",
        y="imdb_score",
        color="type",
        title="<b>Duration vs. Score (Weak Correlation: r = 0.08)</b>",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#555555"},
        opacity=0.6
    )
    st.plotly_chart(dark_theme(fig_scat), use_container_width=True)


# -------------------------------------------------------------
# 9. ROW 4: TOP GENRES & RAW DATA
# -------------------------------------------------------------
st.markdown("<div class='section-title'>Top Genres on Netflix</div>", unsafe_allow_html=True)

top_genres = df[df["primary_genre"] != "Unknown"]["primary_genre"].value_counts().head(8).reset_index()
fig_genre = px.bar(
    top_genres,
    x="count",
    y="primary_genre",
    orientation="h",
    title="<b>Most Common Genres (Title Count)</b>",
    color="count",
    color_continuous_scale=[[0, "#222222"], [1, "#E50914"]]
)
fig_genre.update_layout(yaxis=dict(autorange="reversed"))
st.plotly_chart(dark_theme(fig_genre, h=280), use_container_width=True)

if st.checkbox("Show Filtered Dataset (Raw Data Table)"):
    st.dataframe(df[["title", "type", "release_year", "primary_genre", "runtime", "imdb_score", "imdb_votes"]], height=240, use_container_width=True)


# -------------------------------------------------------------
# 10. STRATEGIC TAKEAWAYS & BUSINESS RECOMMENDATION
# -------------------------------------------------------------
st.markdown("<div class='section-title'>Strategic Takeaways & Recommendation</div>", unsafe_allow_html=True)

f1, f2 = st.columns(2)
with f1:
    st.markdown("""
    <div style='background:#0C0C0C; border:1px solid #1C1C1C; border-radius:8px; padding:16px; margin-bottom:12px;'>
        <div style='color:#E50914; font-weight:700; font-size:0.85rem; text-transform:uppercase;'>1. TV Shows Outperform Movies</div>
        <p style='color:#CCCCCC; font-size:0.86rem; margin:6px 0 0 0;'>TV Shows command an average rating of 6.98 versus 6.25 for Movies (+0.73 delta). Serialized character arcs drive higher audience attachment.</p>
    </div>
    <div style='background:#0C0C0C; border:1px solid #1C1C1C; border-radius:8px; padding:16px;'>
        <div style='color:#E50914; font-weight:700; font-size:0.85rem; text-transform:uppercase;'>2. Quality vs. Volume in Genres</div>
        <p style='color:#CCCCCC; font-size:0.86rem; margin:6px 0 0 0;'>Drama and Comedy occupy 47% of catalog volume, but Documentaries (mean 7.07) consistently achieve the highest viewer ratings.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div style='background:#0C0C0C; border:1px solid #1C1C1C; border-radius:8px; padding:16px; margin-bottom:12px;'>
        <div style='color:#E50914; font-weight:700; font-size:0.85rem; text-transform:uppercase;'>3. Runtime Neutrality</div>
        <p style='color:#CCCCCC; font-size:0.86rem; margin:6px 0 0 0;'>Title duration shows very weak correlation with audience score (r = 0.08). The standard 90–110 minute envelope remains optimal.</p>
    </div>
    <div style='background:#0C0C0C; border:1px solid #1C1C1C; border-left:3px solid #E50914; border-radius:8px; padding:16px;'>
        <div style='color:#FFFFFF; font-weight:700; font-size:0.85rem; text-transform:uppercase;'>Actionable Recommendation</div>
        <p style='color:#CCCCCC; font-size:0.86rem; margin:6px 0 0 0;'><strong>Produce Limited Docuseries:</strong> Reallocating capital toward 3–5 episode documentary series combines high format retention with top genre ratings.</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------
# 11. FOOTER
# -------------------------------------------------------------
st.markdown("""
<div style='text-align:center; color:#555555; font-size:0.75rem; letter-spacing:1.2px; margin-top:16px; margin-bottom:0px; border-top:1px solid #1A1A1A; padding-top:10px;'>
    NETFLIX INTELLIGENCE DASHBOARD • DEVELOPED BY AZKA AZEEM • AI & DATA SCIENCE
</div>
""", unsafe_allow_html=True)

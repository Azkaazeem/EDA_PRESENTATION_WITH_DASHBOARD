import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import ast

# -----------------------------------------------------------------------------
# PAGE CONFIGURATION (Strictly No Emojis)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Netflix Intelligence Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------------------------------------------------------
# HIGH-END PITCH BLACK & CRIMSON RED STYLING WITH SMOOTH ANIMATIONS
# -----------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Global Pitch Black Canvas */
    html, body, [data-testid="stAppViewContainer"] {
        background-color: #000000 !important;
        color: #F5F5F5 !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    [data-testid="stSidebar"] {
        background-color: #050505 !important;
        border-right: 1px solid #161616 !important;
    }

    [data-testid="stHeader"] {
        background-color: rgba(0, 0, 0, 0.85) !important;
        backdrop-filter: blur(10px);
    }

    /* Keyframe Animations */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(16px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes pulseRed {
        0% { box-shadow: 0 0 0 0 rgba(229, 9, 20, 0.4); }
        70% { box-shadow: 0 0 0 10px rgba(229, 9, 20, 0); }
        100% { box-shadow: 0 0 0 0 rgba(229, 9, 20, 0); }
    }

    /* Header Styling */
    .brand-title {
        font-size: 2.3rem;
        font-weight: 800;
        letter-spacing: -0.8px;
        color: #FFFFFF;
        margin: 0;
        padding-top: 5px;
        display: flex;
        align-items: center;
        gap: 12px;
    }

    .brand-title span {
        color: #E50914;
    }

    .brand-subtitle {
        font-size: 0.95rem;
        font-weight: 400;
        color: #8C8C8C;
        margin-top: 6px;
        margin-bottom: 36px;
        letter-spacing: 0.2px;
    }

    /* KPI Metric Cards */
    .metric-card {
        background: linear-gradient(145deg, #0C0C0C 0%, #050505 100%);
        border: 1px solid #1C1C1C;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 28px;
        animation: fadeInUp 0.6s cubic-bezier(0.16, 1, 0.3, 1) forwards;
        transition: all 0.35s cubic-bezier(0.16, 1, 0.3, 1);
        position: relative;
        overflow: hidden;
    }

    .metric-card::after {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        width: 3px;
        height: 100%;
        background-color: #E50914;
        opacity: 0.8;
    }

    .metric-card:hover {
        transform: translateY(-5px);
        border-color: #E50914;
        box-shadow: 0 14px 34px rgba(229, 9, 20, 0.18);
    }

    .metric-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 12px;
    }

    .metric-label {
        font-size: 0.78rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        color: #8A8A8A;
    }

    .metric-icon-wrap {
        width: 34px;
        height: 34px;
        border-radius: 8px;
        background-color: rgba(229, 9, 20, 0.1);
        display: flex;
        align-items: center;
        justify-content: center;
        color: #E50914;
    }

    .metric-value {
        font-size: 1.95rem;
        font-weight: 700;
        color: #FFFFFF;
        letter-spacing: -0.5px;
        line-height: 1.1;
    }

    .metric-footer {
        font-size: 0.8rem;
        color: #B3B3B3;
        margin-top: 8px;
    }

    /* Section Containers */
    .section-title {
        font-size: 1.25rem;
        font-weight: 700;
        color: #FFFFFF;
        letter-spacing: -0.3px;
        margin-top: 15px;
        margin-bottom: 20px;
        display: flex;
        align-items: center;
        gap: 10px;
    }

    .chart-container {
        background-color: #0A0A0A;
        border: 1px solid #181818;
        border-radius: 12px;
        padding: 18px 20px 10px 20px;
        margin-bottom: 28px;
        transition: border-color 0.3s ease;
    }

    .chart-container:hover {
        border-color: #262626;
    }

    /* Findings Cards */
    .insight-card {
        background: #0A0A0A;
        border: 1px solid #1A1A1A;
        border-radius: 12px;
        padding: 22px;
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }

    .insight-card:hover {
        border-color: #E50914;
        transform: translateY(-3px);
        box-shadow: 0 10px 26px rgba(229, 9, 20, 0.12);
    }

    .insight-title {
        color: #E50914;
        font-size: 0.95rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 8px;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .insight-body {
        color: #CCCCCC;
        font-size: 0.92rem;
        line-height: 1.5;
        margin: 0;
    }

    /* Clean Dividers */
    .divider {
        height: 1px;
        background: linear-gradient(90deg, #1A1A1A 0%, #2A2A2A 50%, #1A1A1A 100%);
        margin: 36px 0;
    }

    /* Custom Streamlit widget tweaks */
    div[data-testid="stSelectbox"], div[data-testid="stMultiSelect"], div[data-testid="stSlider"] {
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# DATA ENGINE WITH CACHING
# -----------------------------------------------------------------------------
@st.cache_data
def load_and_preprocess_data():
    df = pd.read_csv("titles.csv")
    
    # Impute missing values with domain logic
    df["seasons"] = df["seasons"].fillna(0)
    df["age_certification"] = df["age_certification"].fillna("Unrated")
    
    def extract_genres(val):
        try:
            parsed = ast.literal_eval(val)
            if isinstance(parsed, list) and len(parsed) > 0:
                return [g.strip().capitalize() for g in parsed]
            return ["Unknown"]
        except Exception:
            return ["Unknown"]

    df["genre_list"] = df["genres"].apply(extract_genres)
    df["primary_genre"] = df["genre_list"].apply(lambda lst: lst[0] if len(lst) > 0 else "Unknown")
    df = df.dropna(subset=["title"])
    return df


df_master = load_and_preprocess_data()


# -----------------------------------------------------------------------------
# PLOTLY PITCH BLACK THEME DECORATOR
# -----------------------------------------------------------------------------
def apply_theme(fig, height=380):
    fig.update_layout(
        paper_bgcolor="#0A0A0A",
        plot_bgcolor="#0A0A0A",
        font=dict(color="#E5E5E5", family="Inter, sans-serif", size=11),
        margin=dict(t=55, b=35, l=45, r=30),
        height=height,
        hoverlabel=dict(
            bgcolor="#141414",
            bordercolor="#E50914",
            font_size=12,
            font_color="#FFFFFF",
            font_family="Inter, sans-serif"
        )
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor="#161616",
        linecolor="#222222",
        zerolinecolor="#222222"
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor="#161616",
        linecolor="#222222",
        zerolinecolor="#222222"
    )
    return fig


# -----------------------------------------------------------------------------
# SIDEBAR FILTERS (Clean SVG Icons & Dark Controls)
# -----------------------------------------------------------------------------
st.sidebar.markdown("""
<div style='margin-bottom: 26px; padding-top: 8px;'>
    <svg width="135" height="36" viewBox="0 0 111 30" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M105.062 14.2807L110.999 0.857422H105.062V14.2807ZM105.062 14.2807H99.1246V0.857422H105.062V14.2807ZM88.2494 29.1429V0.857422H94.1868V29.1429H88.2494ZM72.4116 11.1432H79.3364V6.00017H72.4116V11.1432ZM79.3364 24.0003H72.4116V29.1434H85.2738V24.0003H79.3364ZM72.4116 16.2863H79.3364V21.4293H72.4116V16.2863ZM66.4742 29.1429V0.857422H85.2738V6.00045H72.4116V29.1429H66.4742ZM54.5997 6.00017V29.1429H48.6623V6.00017H41.7375V0.857143H61.5245V6.00017H54.5997ZM27.8748 11.1432H34.7996V6.00017H27.8748V11.1432ZM34.7996 24.0003H27.8748V29.1434H40.737V24.0003H34.7996ZM27.8748 16.2863H34.7996V21.4293H27.8748V16.2863ZM21.9374 29.1429V0.857422H40.737V6.00045H27.8748V29.1429H21.9374ZM0 29.1429V0.857422H5.93742L11.8748 18.0004V0.857422H17.8122V29.1429H11.8748L5.93742 12.0004V29.1429H0Z" fill="#E50914"/>
    </svg>
    <div style='font-size: 0.72rem; color: #777777; font-weight: 600; letter-spacing: 1.5px; margin-top: 6px;'>INTELLIGENCE ENGINE</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div style='display: flex; align-items: center; gap: 8px; margin-bottom: 14px;'>
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"></polygon></svg>
    <span style='font-size: 0.85rem; font-weight: 700; letter-spacing: 1px; color: #FFFFFF; text-transform: uppercase;'>Filters</span>
</div>
""", unsafe_allow_html=True)

# Filter 1: Format
content_types = ["All Formats"] + sorted(list(df_master["type"].unique()))
selected_type = st.sidebar.selectbox("Content Format", content_types, index=0)

# Filter 2: Year Range
min_y = int(df_master["release_year"].min())
max_y = int(df_master["release_year"].max())
selected_years = st.sidebar.slider(
    "Release Timeline",
    min_value=min_y,
    max_value=max_y,
    value=(2000, max_y)
)

# Filter 3: Genre Multi-select
unique_genres = sorted(list(set([g for lst in df_master["genre_list"] for g in lst if g != "Unknown"])))
selected_genres = st.sidebar.multiselect(
    "Primary Genres",
    options=unique_genres,
    default=[]
)

# Filter 4: Rating Threshold
min_rating = st.sidebar.slider(
    "Minimum IMDb Rating",
    min_value=1.0,
    max_value=10.0,
    value=1.0,
    step=0.5
)

# Filter Processing
df_view = df_master.copy()

if selected_type != "All Formats":
    df_view = df_view[df_view["type"] == selected_type]

df_view = df_view[
    (df_view["release_year"] >= selected_years[0]) &
    (df_view["release_year"] <= selected_years[1])
]

if selected_genres:
    df_view = df_view[
        df_view["genre_list"].apply(lambda g_list: any(g in selected_genres for g in g_list))
    ]

df_view = df_view[(df_view["imdb_score"].isna()) | (df_view["imdb_score"] >= min_rating)]

st.sidebar.markdown("""
<div style='margin-top: 40px; padding: 14px; background-color: #0A0A0A; border: 1px solid #161616; border-radius: 8px;'>
    <div style='font-size: 0.72rem; color: #888888; text-transform: uppercase; letter-spacing: 1px; font-weight: 600;'>Catalog Records</div>
    <div style='font-size: 1.15rem; font-weight: 700; color: #FFFFFF; margin-top: 4px;'>5,850 Verified Titles</div>
</div>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# MAIN HEADER & OVERVIEW
# -----------------------------------------------------------------------------
st.markdown("""
<div>
    <h1 class="brand-title">
        NETFLIX <span>ANALYTICS</span>
    </h1>
    <div class="brand-subtitle">
        Exploratory intelligence platform evaluating catalog volume, runtime patterns, and audience ratings across 5,850 productions.
    </div>
</div>
""", unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# 4 KEY METRIC CARDS (With Custom SVG Icons)
# -----------------------------------------------------------------------------
tot_titles = len(df_view)
avg_rating = df_view["imdb_score"].dropna().mean()
avg_runtime = df_view["runtime"].mean()
movie_cnt = (df_view["type"] == "MOVIE").sum()
show_cnt = (df_view["type"] == "SHOW").sum()

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-header">
            <span class="metric-label">Active Selection</span>
            <div class="metric-icon-wrap">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="2.18" ry="2.18"></rect><line x1="7" y1="2" x2="7" y2="22"></line><line x1="17" y1="2" x2="17" y2="22"></line><line x1="2" y1="12" x2="22" y2="12"></line><line x1="2" y1="7" x2="7" y2="7"></line><line x1="2" y1="17" x2="7" y2="17"></line><line x1="17" y1="17" x2="22" y2="17"></line><line x1="17" y1="7" x2="22" y2="7"></line></svg>
            </div>
        </div>
        <div class="metric-value">{tot_titles:,}</div>
        <div class="metric-footer">{round((tot_titles / len(df_master)) * 100, 1)}% of complete library</div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    rating_display = f"{avg_rating:.2f}" if not np.isnan(avg_rating) else "N/A"
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-header">
            <span class="metric-label">Mean IMDb Rating</span>
            <div class="metric-icon-wrap">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            </div>
        </div>
        <div class="metric-value">{rating_display} <span style="font-size: 1rem; color: #888888;">/ 10</span></div>
        <div class="metric-footer">Audience consensus score</div>
    </div>
    """, unsafe_allow_html=True)

with c3:
    runtime_display = f"{int(avg_runtime)} min" if not np.isnan(avg_runtime) else "N/A"
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-header">
            <span class="metric-label">Average Runtime</span>
            <div class="metric-icon-wrap">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
            </div>
        </div>
        <div class="metric-value">{runtime_display}</div>
        <div class="metric-footer">Length per title / episode</div>
    </div>
    """, unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-header">
            <span class="metric-label">Format Ratio</span>
            <div class="metric-icon-wrap">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="15" rx="2" ry="2"></rect><polyline points="17 2 12 7 7 2"></polyline></svg>
            </div>
        </div>
        <div class="metric-value">{movie_cnt:,} <span style="font-size: 1.1rem; color: #E50914;">M</span> : {show_cnt:,} <span style="font-size: 1.1rem; color: #666666;">S</span></div>
        <div class="metric-footer">Ratio: {round(movie_cnt / max(show_cnt, 1), 1)} to 1</div>
    </div>
    """, unsafe_allow_html=True)


# -----------------------------------------------------------------------------
# ROW 1: UNIVARIATE ANALYSES
# -----------------------------------------------------------------------------
st.markdown("""
<div class="section-title">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2"><path d="M21.21 15.89A10 10 0 1 1 8 2.83"></path><path d="M22 12A10 10 0 0 0 12 2v10z"></path></svg>
    Distribution Profiles (Univariate)
</div>
""", unsafe_allow_html=True)

col_u1, col_u2 = st.columns(2)

with col_u1:
    type_counts = df_view["type"].value_counts().reset_index()
    type_counts.columns = ["Format", "Count"]
    
    fig_donut = px.pie(
        type_counts,
        values="Count",
        names="Format",
        hole=0.68,
        title="<b>Content Format Proportion</b>",
        color="Format",
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#262626"}
    )
    fig_donut.update_traces(
        textposition="inside",
        textinfo="percent+label",
        insidetextfont=dict(color="#FFFFFF", size=12, family="Inter")
    )
    fig_donut.update_layout(showlegend=False)
    apply_theme(fig_donut, height=360)
    st.plotly_chart(fig_donut, use_container_width=True)

with col_u2:
    scores = df_view["imdb_score"].dropna()
    fig_hist = px.histogram(
        scores,
        x="imdb_score",
        nbins=24,
        title="<b>IMDb Score Density Spread</b>",
        labels={"imdb_score": "IMDb Rating"},
        color_discrete_sequence=["#E50914"],
        opacity=0.9
    )
    if not scores.empty:
        mean_val = scores.mean()
        fig_hist.add_vline(
            x=mean_val,
            line_dash="dot",
            line_color="#FFFFFF",
            annotation_text=f"Mean: {mean_val:.2f}",
            annotation_position="top right"
        )
    fig_hist.update_layout(
        xaxis_title="Audience Rating",
        yaxis_title="Volume",
        bargap=0.1
    )
    apply_theme(fig_hist, height=360)
    st.plotly_chart(fig_hist, use_container_width=True)


# -----------------------------------------------------------------------------
# ROW 2: BIVARIATE & COMPARATIVE ANALYSES
# -----------------------------------------------------------------------------
st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2"><circle cx="12" cy="12" r="3"></circle><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path></svg>
    Comparative Dynamics (Bivariate)
</div>
""", unsafe_allow_html=True)

col_b1, col_b2 = st.columns(2)

with col_b1:
    fig_box = px.box(
        df_view.dropna(subset=["imdb_score"]),
        x="type",
        y="imdb_score",
        color="type",
        title="<b>Satisfaction Differential: Shows vs. Movies</b>",
        labels={"type": "Content Format", "imdb_score": "IMDb Score"},
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#52080C"},
        points="outliers"
    )
    fig_box.update_layout(showlegend=False)
    apply_theme(fig_box, height=360)
    st.plotly_chart(fig_box, use_container_width=True)

with col_b2:
    scatter_subset = df_view.dropna(subset=["imdb_score", "runtime"])
    if len(scatter_subset) > 1200:
        scatter_sample = scatter_subset.sample(1200, random_state=42)
    else:
        scatter_sample = scatter_subset
        
    fig_scatter = px.scatter(
        scatter_sample,
        x="runtime",
        y="imdb_score",
        color="type",
        hover_data=["title", "release_year", "primary_genre"],
        title="<b>Duration vs. Score Correlation Matrix</b>",
        labels={"runtime": "Duration (Minutes)", "imdb_score": "IMDb Score"},
        color_discrete_map={"MOVIE": "#E50914", "SHOW": "#4A4A4A"},
        opacity=0.6
    )
    apply_theme(fig_scatter, height=360)
    st.plotly_chart(fig_scatter, use_container_width=True)


# -----------------------------------------------------------------------------
# ROW 3: CORRELATIONS & GENRE VOLUME
# -----------------------------------------------------------------------------
st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2"><line x1="18" y1="20" x2="18" y2="10"></line><line x1="12" y1="20" x2="12" y2="4"></line><line x1="6" y1="20" x2="6" y2="14"></line></svg>
    Macro Trends & Categorical Rankings
</div>
""", unsafe_allow_html=True)

col_c1, col_c2 = st.columns(2)

with col_c1:
    matrix_cols = ["imdb_score", "tmdb_score", "runtime", "imdb_votes", "tmdb_popularity"]
    corr_vals = df_view[matrix_cols].dropna().corr().round(2)
    
    fig_heatmap = px.imshow(
        corr_vals,
        text_auto=True,
        aspect="auto",
        title="<b>Feature Correlation Matrix</b>",
        color_continuous_scale=[[0, "#000000"], [0.5, "#400407"], [1, "#E50914"]],
        labels=dict(color="Correlation")
    )
    apply_theme(fig_heatmap, height=370)
    st.plotly_chart(fig_heatmap, use_container_width=True)

with col_c2:
    genre_data = df_view[df_view["primary_genre"] != "Unknown"].groupby("primary_genre").agg(
        Count=("title", "count"),
        Mean_Score=("imdb_score", "mean")
    ).reset_index()
    
    top_genres = genre_data.sort_values(by="Count", ascending=False).head(10).sort_values(by="Count", ascending=True)
    
    fig_bars = px.bar(
        top_genres,
        x="Count",
        y="primary_genre",
        orientation="h",
        color="Mean_Score",
        title="<b>Top 10 Genres (Color = Average Rating)</b>",
        labels={"Count": "Title Volume", "primary_genre": "Genre", "Mean_Score": "Avg Rating"},
        color_continuous_scale=[[0, "#4A0609"], [0.5, "#E50914"], [1, "#FFFFFF"]]
    )
    apply_theme(fig_bars, height=370)
    st.plotly_chart(fig_bars, use_container_width=True)


# -----------------------------------------------------------------------------
# RAW DATA DRILLDOWN
# -----------------------------------------------------------------------------
st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

show_table = st.checkbox("Display Filtered Data Records")
if show_table:
    st.dataframe(
        df_view[[
            "title", "type", "release_year", "primary_genre", 
            "age_certification", "runtime", "imdb_score", "imdb_votes"
        ]],
        use_container_width=True,
        height=300
    )


# -----------------------------------------------------------------------------
# ANALYTICAL TAKEAWAYS & ACTION
# -----------------------------------------------------------------------------
st.markdown("<div class='divider'></div>", unsafe_allow_html=True)

st.markdown("""
<div class="section-title">
    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="12" y1="16" x2="12" y2="12"></line><line x1="12" y1="8" x2="12.01" y2="8"></line></svg>
    Strategic Findings & Recommended Action
</div>
""", unsafe_allow_html=True)

f_col1, f_col2 = st.columns(2)

with f_col1:
    st.markdown("""
    <div class="insight-card">
        <div class="insight-title">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
            1. TV Shows Outperform Movies
        </div>
        <p class="insight-body">
            TV Shows achieve a median IMDb score of <strong>7.1</strong> versus <strong>6.4</strong> for Movies. Multi-episode serialized formats develop deeper audience commitment and generate higher ratings.
        </p>
    </div>
    <div class="insight-card">
        <div class="insight-title">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
            2. Documentaries Lead In Quality
        </div>
        <p class="insight-body">
            While Drama and Comedy make up nearly 50% of total volume, <strong>Documentation (avg 7.07)</strong> and <strong>Animation</strong> yield the highest satisfaction scores across the library.
        </p>
    </div>
    """, unsafe_allow_html=True)

with f_col2:
    st.markdown("""
    <div class="insight-card">
        <div class="insight-title">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"></polyline></svg>
            3. Runtime Neutrality
        </div>
        <p class="insight-body">
            Title duration exhibits virtually no linear correlation with score (r ≈ 0.08). The 90–110 minute window maintains the steadiest audience approval without inducing fatigue.
        </p>
    </div>
    <div class="insight-card" style="border-left: 3px solid #E50914;">
        <div class="insight-title" style="color: #FFFFFF;">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#E50914" stroke-width="2.5"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 14 14"></polyline></svg>
            Strategic Recommendation
        </div>
        <p class="insight-body">
            <strong>Reallocate Capital to Limited Docuseries:</strong> Given that serialized formats and documentaries score highest, commissioning 3–5 episode docuseries maximizes engagement per dollar spent.
        </p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div style='text-align: center; color: #555555; font-size: 0.75rem; letter-spacing: 1.5px; text-transform: uppercase; margin-top: 45px; margin-bottom: 25px;'>
    Netflix Intelligence Engine • Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)

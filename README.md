# 🎬 Netflix Content & Rating Trends: Exploratory Data Analysis & Streamlit Dashboard

An end-to-end data science project analyzing **5,850 movies and TV shows** on Netflix. This repository features a comprehensive Jupyter Notebook for exploratory data analysis (EDA), data cleaning, statistical evaluations, and an interactive **Streamlit Dashboard** deployed to the web.

---

## 🌐 Live Streamlit Dashboard
🔗 **Live Application Link:** *(Deploying on [Streamlit Community Cloud](https://share.streamlit.io))*  
👉 *Local URL:* `http://localhost:8501`

---

## 📊 Project Highlights & Rubric Checklist

- **Dataset Size:** 5,850 rows and 15 columns (Meets 1,000–100,000 row requirement).
- **Data Variety:** 7 continuous/discrete numeric variables and 8 categorical/text variables.
- **Data Cleaning:** Handled missing values (imputed unrated titles & movie seasons), proved 0 duplicate rows, and performed IQR outlier detection on 2 columns (`runtime` and `imdb_votes`).
- **Statistical EDA:** 8 core questions answered with univariate distributions, bivariate scatter plots, violin/box group comparisons, and a correlation heatmap.
- **Interactive Dashboard:** Built with Streamlit and Plotly, featuring `@st.cache_data`, 4 dynamic KPI cards, multi-level sidebar filters, raw data inspection, and analytical takeaways.
- **Google Slides Deck:** 15 visual slides formatted with $\le 25$ words per slide, big numbers, and exported high-resolution chart assets.

---

## 📁 Repository Structure

```text
├── app.py                   # Streamlit web application
├── netflix_eda.ipynb        # Complete executed Jupyter Notebook (7 steps)
├── titles.csv               # Netflix dataset (Kaggle: Victor Soeiro)
├── requirements.txt         # Project dependencies for Streamlit Cloud
├── .gitignore               # Git ignore rules for virtual environments
├── README.md                # Project documentation and summary
└── images/                  # High-resolution chart exports for slides
    ├── 01_missing_values.png
    ├── 02_outliers_runtime_votes.png
    ├── 03_univariate_type.png
    ├── 04_univariate_rating.png
    ├── 05_bivariate_scatter.png
    ├── 06_correlation_heatmap.png
    ├── 07_score_by_type.png
    ├── q1_type_share.png
    ├── q2_rating_density.png
    ├── q3_violin_ratings.png
    ├── q4_runtime_trend.png
    ├── q5_score_popularity_corr.png
    ├── q6_age_cert_scores.png
    ├── q7_release_trend.png
    └── q8_top_genres.png
```

---

## 🔍 The 8 Core Analytical Questions

1. **Question 1 (Univariate - Categorical):** What is the breakdown between Movies and TV Shows across the Netflix catalog?  
   *Finding:* Movies account for **64.0% (3,744)**, while TV Shows comprise **36.0% (2,106)**.
2. **Question 2 (Univariate - Numeric):** How are audience ratings distributed across all titles?  
   *Finding:* IMDb scores follow a bell curve centered at a mean of **6.51** and median of **6.60**.
3. **Question 3 (Group Comparison):** Do TV Shows achieve significantly higher average viewer ratings than Movies?  
   *Finding:* **Yes.** TV Shows command an average rating of **6.98** compared to **6.25** for standalone Movies.
4. **Question 4 (Bivariate - Numeric vs Numeric):** Does longer title duration correlate with higher audience satisfaction?  
   *Finding:* **No.** Runtime and rating have negligible correlation ($r \approx 0.08$); the 90–115 minute range is optimal.
5. **Question 5 (Bivariate - Heatmap):** How strongly do viewer scores, popularity metrics, and runtimes correlate?  
   *Finding:* IMDb and TMDB scores share strong consistency ($r = 0.60$), validating audience agreement across platforms.
6. **Question 6 (Group Comparison):** Which content age certifications yield the highest average ratings?  
   *Finding:* Mature content (`TV-MA`) and Family-oriented content (`TV-PG`, `TV-Y`) maintain higher ratings than teen ratings (`PG-13`, `TV-14`).
7. **Question 7 (Temporal Trend):** How has Netflix's content addition volume evolved across release years?  
   *Finding:* Exponential expansion began in 2015, peaking between 2019 and 2021 during original programming ramp-up.
8. **Question 8 (Univariate / Frequency):** What are the top primary genres produced on Netflix?  
   *Finding:* **Drama** (1,421 titles) and **Comedy** (1,305 titles) dominate 47% of catalog volume.

---

## 💡 Key Findings & Actionable Recommendations

### 📌 3 Key Findings
1. **Serialized Retention Over Standalone Cinema:** TV Shows outperform movies in audience satisfaction (+0.73 rating margin) due to deeper character arcs and voluntary multi-episode commitment.
2. **Quality vs. Quantity in Genres:** While Drama and Comedy represent nearly half the catalog, niche genres like **Documentation (mean 7.07)** and **Animation** achieve the highest satisfaction scores.
3. **Runtime Neutrality:** Longer runtimes do not improve ratings. Overly long movies (>180 min) suffer from high rating volatility.

### 🎯 1 Actionable Recommendation
* **Invest in Limited Documentary Series (3–5 Episodes):** Combining the superior audience engagement of the TV series format with the consistently high ratings of documentaries offers Netflix the highest viewer satisfaction and retention per production dollar spent.

---

## 🚀 Local Installation & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Azkaazeem/EDA_PRESENTATION_WITH_DASHBOARD.git
   cd EDA_PRESENTATION_WITH_DASHBOARD
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   # Windows:
   .\venv\Scripts\activate
   # Mac/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch Streamlit Dashboard:**
   ```bash
   streamlit run app.py
   ```
   Open your browser at `http://localhost:8501`.

5. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook netflix_eda.ipynb
   ```

---

## 👩‍💻 Author
- **Azka Azeem**
- AI & Data Science Student

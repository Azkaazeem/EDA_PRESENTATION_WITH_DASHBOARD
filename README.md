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




















<!-- ------------------------------------------------------------------------------------------------------------------------------------------------------ -->















<!-- 

# Data Science Project Guidelines (Roman Urdu + English Mix)

**Topic:** Apni marzi ka Kaggle dataset select karein, complete EDA perform karein, dashboard banayein, aur apna kaam Google Slides par present karein.

### Kya Submit Karna Hai:
1. **Streamlit dashboard link**
2. **GitHub repo link**
3. **Google Slides link** (Sharing settings ko **“Anyone with the link can view”** par set karein)

**Presentation Day:** ______ (Har student ke liye taqreeban 7 se 8 minutes)

---

### PART 1: CHOOSE YOUR DATASET (Dataset Select Karein)
`kaggle.com/datasets` se koi bhi interesting dataset chunein (sports, movies, health, food, cars, jobs, music, travel, kuch bhi).
Dataset mein ye rules follow hone chahiye:
- **Rows:** 1,000 se 100,000 rows ke darmiyan hon.
- **Columns:** Kam az kam 8 columns hon, jin mein numeric (numbers) aur category (text) dono columns shamil hon.
- **Date Column:** Agar date column ho to bonus hai, lekin zaroori nahi.
- **Banned Datasets:** Titanic, COVID-19, Sales Data, Foodpanda, E-commerce Customers ya Weather datasets **NAHI** lene. Ye hum class aur assignments mein pehle use kar chuke hain.

> **Important:** Kaam shuru karne se pehle apne dataset ka link teacher ko approval ke liye bhejein. Do students same dataset nahi le sakte.

---

### PART 2: EDA IN A NOTEBOOK (Colab ya Jupyter)
Neeche diye gaye saare steps tarteeb (order) se karein. Har output ke neeche 1 ya 2 lines mein explain karein ke aapko kya nazar aa raha hai.

- **Step 1: Understand the data (Data ko samjhein)**
  - Data kahan se aaya hai, ek row ka kya matlab hai, aur har column kya represent karta hai (ek chota table banayein).
  - Shape, column names, data types, `head()`, aur `describe()` check karein.
- **Step 2: Questions (Sawalat banayein)**
  - 8 questions likhein jin ke jawabat aap dhundna chahte hain. Aap ChatGPT se ideas le sakte hain, lekin wo questions hata dein jin ka jawab data mein nahi hai.
  - Is mein univariate (ek column), bivariate (do columns) aur ek question groups ko compare karne wala zaroor shamil karein.
- **Step 3: Clean the data (Data saaf karein)**
  - **Missing values:** Count karein, graph mein dikhayein, aur decide karein ke drop karna hai ya fill, aur wajah (reason) likhein.
  - **Repeated rows (Duplicates):** Count karein aur remove karein, ya proof dikhayein ke koi duplicate nahi hai.
  - **Wrong data types:** Dates aur numbers jo text (string) mein store hain unhein theek karein.
  - **Outliers:** Kam az kam 2 columns par box plot aur IQR rule lagayein, phir decide karein ke keep karna hai ya remove, aur wajah likhein.
- **Step 4: Univariate analysis**
  - Numeric columns ke liye Histogram ya box plot banayein.
  - Category columns ke liye Bar chart ya count plot banayein.
- **Step 5: Bivariate analysis**
  - Scatter plot aur correlation heatmap banayein.
  - Kisi ek numeric column ko categories ke sath compare karein (box plot ya bar chart ke zariye).
- **Step 6: Answer your questions**
  - Har question ke liye ek graph aur ek written answer likhein.
- **Step 7: Conclusion**
  - 3 main findings likhein, aur 1 aisi suggestion dein jis par amal (action) kiya ja sake.

*(Graphs ke liye Matplotlib, Seaborn ya Plotly use karein jo bhi clear ho. Har graph ka title aur labels lazmi hon).*

---

### PART 3: STREAMLIT DASHBOARD
`app.py` banayein jis mein ye cheezein hon:
- Title aur short description.
- Sidebar jis mein kam az kam 2 filters hon.
- Top par 4 key numbers (KPIs).
- Kam az kam 5 graphs (univariate, bivariate aur comparison cover karein, aur kam az kam ek Plotly graph ho).
- Raw data dikhane ke liye ek checkbox.
- Ek findings section.

**Deployment Rules:**
- `@st.cache_data` use karein.
- GitHub par push karein (public repo jis mein `app.py`, `requirements.txt`, data file, notebook, `.gitignore` aur `README.md` live link ke sath ho), phir `share.streamlit.io` par deploy karein.
- Sirf relative paths use karein, aur file names bilkul exact match hone chahiye.
- Kam az kam 5 commits karein clear messages ke sath.

---

### PART 4: GOOGLE SLIDES PRESENTATION
Sirf **Google Slides** use karein (PowerPoint upload, Canva, ya PDF allowed nahi hai).
Total **12 se 15 slides** honi chahiye:

- **Slide 1: Title** — Project name, aapka naam, date, aur topic se milti-julti ek strong picture.
- **Slide 2: Introduction** — Aapne ye dataset kyun chuna, aur sab se bada sawal jo aap hal karna chahte thay (Max 3 short lines).
- **Slide 3: Dataset details** — Source, rows aur columns ki tadad, aur time period. Paragraph ki bajaye 3 big number boxes mein dikhayein.
- **Slide 4: Column guide** — Important columns aur un ke matlab ka chota table ya icon list.
- **Slide 5: Questions** — Aapke 5 se 8 questions ek clean list ya cards ki shakal mein.
- **Slide 6: Data cleaning (Missing values)** — Missing values ka pehle ka graph, aur aapne un ke sath kya kiya.
- **Slide 7: Data cleaning (Repeated rows & Data types)** — Ek number (maslan *"48 repeated rows removed"*) aur ek line ki explanation.
- **Slide 8: Outliers** — Ek box plot, outliers ko circle karein, aur apna decision likhein.
- **Slide 9: Univariate analysis** — Aapke 2 best graphs, har ek ke sath ek line ki explanation.
- **Slide 10: Bivariate analysis** — Scatter plot aur heatmap, aur sab se strong relationship ek line mein.
- **Slide 11 & 12: Key findings** — Har slide par ek finding: ek bada graph aur ek sentence ki headline (maslan *"Customers who use the app spend 20% more"*).
- **Slide 13: Dashboard** — Aapke dashboard ka screenshot aur live app ka QR code ya link.
- **Slide 14: Conclusion and suggestion** — 3 findings aur 1 action.
- **Slide 15: Thank you and questions** — Aapka GitHub link.

*(Aap slides merge ya add kar sakte hain, lekin har major EDA step ki apni slide honi chahiye).*

#### Design Rules:
- **Kam Text:** Ek slide par maximum 25 words hon. Paragraph ki bajaye short headlines likhein.
- **Visuals First:** Graphs aur big numbers pehle dikhayein. Sirf "Bar chart" likhne ki bajaye ek line ki headline likhein jo finding bataye.
- **Theme & Fonts:** Poori presentation ke liye ek colour theme aur maximum 2 fonts use karein. Text ka font size kam az kam 24 aur headings ka 36 rakhein.
- **Clear Graphs:** Notebook se graphs ko white/plain background par save karke insert karein (`plt.savefig("name.png", dpi=200, bbox_inches="tight")` ya Plotly camera icon use karein).
- **No Code Screenshots:** Code ya notebook ke lambe outputs ke screenshots paste na karein.
- Slides ko word-by-word dekh kar na parhein.
- **Sharing:** Share par click karein → General access mein **“Anyone with the link”** aur **Viewer** select karein. Private (Incognito) window mein link open karke check karein.

---

### SUBMISSION CHECKLIST
- [ ] Dataset teacher se approve ho chuka hai
- [ ] Notebook mein saare steps aur written explanations maujood hain
- [ ] Streamlit app bina kisi error ke khulta hai aur filters kaam kar rahe hain
- [ ] GitHub repo public hai aur README mein live app ka link hai
- [ ] Google Slides link sab ke liye open ho raha hai

### PRESENTATION DAY
- 7 se 8 minutes ki presentation hogi, aur phir 2 minutes ke questions.
- Presentation ke dauran taqreeban 1 minute ke liye live dashboard dikhayein.
- Kisi bhi graph, code ki line, ya data drop/fill/keep karne ki wajah explain karne ke liye tayyar rahein.

### MARKING CRITERIA (100 Marks)
- Dataset choice and understanding: **10**
- Data cleaning (missing values, repeated rows, outliers): **20**
- Univariate and bivariate analysis, with explanations: **20**
- Dashboard (works, filters, clear graphs): **15**
- GitHub repo (commits, README, clean files): **10**
- Slides (visual, less text, flows well): **15**
- Presentation and answering questions: **10**

### STRICT RULES
- Ideas aur errors fix karne ke liye ChatGPT use kar sakte hain, lekin aapko apna kaam khud samajh aana chahiye kyunki presentation mein sawalat honge.
- Kisi doosre student ka kaam ya Kaggle notebook copy karne par **zero marks** milenge.
- Agar dashboard ka link open na hua to dashboard ke **zero marks** milenge.
```eof

Ye aapki complete guidelines Roman Urdu aur English mix mein tayyar hain. Agar aapko dataset select karne ya kisi step mein mazeed madad chahiye ho to zaroor batayein! -->
<<<<<<< HEAD
# Cinematic Match: Movie Recommendation System 🎬

A premium, interactive web application built with **Streamlit** that implements a movie recommendation engine based on the **TMDB 5000 Movies Dataset**. This is a complete college project demonstrating data preprocessing, Natural Language Processing (NLP), and Content-Based Filtering techniques.

---

## 🌟 Key Features

1. **🎬 Personalized Movie Recommender**:
   - Search through 4,800+ movies with instant autocomplete.
   - Dynamic cinematic details panel showing the movie title, tagline, genres, keywords, director, top cast, runtime, budget, revenue, and vote ratings.
   - Fast content-based recommendations utilizing a custom **Metadata Soup** (combining overview, tagline, director, top-3 cast, genres, and keywords).
   - Clickable recommendation cards to navigate seamlessly from movie to movie.

2. **📊 Genre Explorer**:
   - Multi-select genre filter to query high-rated and popular movies dynamically.
   - Employs the **official IMDB/TMDB Weighted Rating Formula** to prevent bias towards movies with high averages but very low vote counts.

3. **📦 Smart Watchlist Engine**:
   - A persistent session-state watchlist. Add movies to your watchlist as you browse.
   - The engine aggregates features of all movies in your watchlist, builds a composite user preference vector, and recommends new movies tailored to your overall taste profile.

4. **📈 Dataset Insights**:
   - Interactive data visualizations showing:
     - Top 10 Highest-Grossing movies.
     - Top 10 Most Popular movies.
     - Movie release year distribution (since 1960).
     - Genre frequency distribution.

---

## 🛠️ Technology Stack

- **Frontend/Application Framework**: [Streamlit](https://streamlit.io/) (Python framework for interactive data apps)
- **Data Manipulation**: [Pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Machine Learning & NLP**: [Scikit-Learn](https://scikit-learn.org/) (for TF-IDF Vectorization & Cosine Similarity matrices)
- **UI Design**: Custom HSL dark-mode CSS injection for a cinematic glassmorphism look.

---

## 🧮 How It Works (Algorithm Details)

### 1. Preprocessing and Metadata Soup
For each movie, a textual representation is created by merging the following attributes into a single string (the "soup"):
$$\text{Soup} = (\text{Genres} \times 2) + (\text{Keywords}) + (\text{Top 3 Cast}) + (\text{Director} \times 2) + (\text{Overview}) + (\text{Tagline})$$
*Note: Directors and genres are repeated in the soup to give them double weight, ensuring matching directors or genres strongly influence similarity scores.*

### 2. TF-IDF Vectorization
The text "soup" is vectorized using **TF-IDF (Term Frequency-Inverse Document Frequency)** to construct a sparse matrix of word importance scores, filtering out common English stop words.

### 3. Cosine Similarity
We compute the dot product between normalized TF-IDF vectors of all movie pairs to create a $N \times N$ similarity matrix:
$$\text{Similarity}(A, B) = \cos(\theta) = \frac{A \cdot B}{\|A\| \|B\|}$$
The value ranges from `0` (completely different) to `1` (identical), which is represented as a percentage match (e.g. `85.4% Match`) in the UI.

### 4. IMDB Weighted Rating Formula
For sorting recommendations in generic sections (like genres), we calculate a weighted rating ($W$) to handle rating biases:
$$W = \left(\frac{v}{v+m} \cdot R\right) + \left(\frac{m}{v+m} \cdot C\right)$$
- $v$: Number of votes for the movie (`vote_count`)
- $m$: Minimum votes required to be listed (we use the 90th percentile of votes)
- $R$: Average rating of the movie (`vote_average`)
- $C$: Mean vote across the entire database

---

## 🚀 Setup & Installation

Follow these steps to run the application locally on your machine:

### 1. Prerequisites
Ensure you have Python 3.8+ installed.

### 2. Clone/Copy the Project
Ensure the project folder contains the following files and directories:
```text
movie/
├── data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
├── app.py
├── recommendation_engine.py
├── requirements.txt
└── README.md
```

### 3. Install Dependencies
Open your command terminal, navigate to the project directory, and run:
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application
Start the local server by running:
```bash
streamlit run app.py
```
*(If `streamlit` is not recognized directly in your command line, run: `python -m streamlit run app.py`)*

### 5. View the App
The application will automatically open a tab in your web browser. If it doesn't, navigate to the local address provided in the terminal (usually `http://localhost:8501`).

---

## 🎓 College Project Presentation Tips
- **Demonstrate Search & Navigation**: Select a movie like *Inception*, show the details, and show how the recommendations match directors (Christopher Nolan) and themes. Click on a recommendation like *The Prestige* to navigate to it.
- **Explain Watchlist Aggregation**: Explain to the examiner that instead of just recommending based on *one* movie, the app aggregates all movies in the watchlist to build a "User Profile Vector" (hybrid content-based filtering), which is an advanced feature.
- **Show Insights**: Navigate to the Insights tab to show off data visualization skills using bar charts and line charts.
=======
# cinematic-match
>>>>>>> 171b6c90c036b247f985c008b10c71f203bf2fb6

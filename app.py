import streamlit as st
import pandas as pd
import numpy as np
from recommendation_engine import MovieRecommender
import datetime

# Page configuration
st.set_page_config(
    page_title="Cinematic Match - Movie Recommender",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling
st.markdown("""
<style>
/* Font families and imports */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@700;800&display=swap');

/* Main App styling override */
.stApp {
    background-color: #0b0c10;
    color: #c5c6c7;
}

/* Custom header block */
.header-container {
    text-align: center;
    padding: 2.5rem 1rem;
    background: linear-gradient(135deg, #1f2833 0%, #0b0c10 100%);
    border-bottom: 3px solid #66fcf1;
    border-radius: 12px;
    margin-bottom: 2rem;
    box-shadow: 0 6px 25px rgba(102, 252, 241, 0.15);
}

.header-title {
    font-family: 'Outfit', sans-serif;
    font-weight: 800;
    font-size: 3.5rem;
    background: linear-gradient(to right, #66fcf1, #45a29e, #d800ff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.5rem;
    letter-spacing: -1px;
}

.header-subtitle {
    font-family: 'Inter', sans-serif;
    color: #c5c6c7;
    font-size: 1.2rem;
    letter-spacing: 2px;
    text-transform: uppercase;
}

/* Glassmorphism containers and cards */
.custom-card {
    background-color: #1f2833;
    border-radius: 12px;
    border: 1px solid #45a29e;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
}

.movie-banner {
    background: linear-gradient(90deg, #1f2833 0%, #0b0c10 100%);
    border-left: 6px solid #66fcf1;
    border-radius: 8px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}

.movie-title {
    font-family: 'Outfit', sans-serif;
    color: #ffffff;
    font-size: 2.2rem;
    font-weight: 700;
    margin-bottom: 0.2rem;
}

.movie-tagline {
    font-style: italic;
    color: #66fcf1;
    font-size: 1.1rem;
    margin-bottom: 1rem;
}

/* Metric boxes */
.metric-card {
    background-color: #0b0c10;
    border-radius: 8px;
    border: 1px solid #45a29e;
    padding: 1rem;
    text-align: center;
    box-shadow: inset 0 0 10px rgba(0, 0, 0, 0.5);
}

.metric-val {
    color: #66fcf1;
    font-size: 1.6rem;
    font-weight: 700;
    font-family: 'Outfit', sans-serif;
}

.metric-lbl {
    color: #c5c6c7;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 0.25rem;
}

/* Movie cards in recommendation grids */
.rec-card {
    background-color: #1f2833;
    border-radius: 10px;
    border: 1px solid #45a29e;
    padding: 1.2rem;
    min-height: 280px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    transition: all 0.3s cubic-bezier(0.25, 0.8, 0.25, 1);
    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.25);
    margin-bottom: 1rem;
}

.rec-card:hover {
    transform: translateY(-5px);
    border-color: #66fcf1;
    box-shadow: 0 8px 18px rgba(102, 252, 241, 0.25);
}

.rec-title {
    font-family: 'Outfit', sans-serif;
    color: #ffffff;
    font-size: 1.15rem;
    font-weight: 700;
    line-height: 1.3;
    margin-bottom: 0.4rem;
}

.rec-match-badge {
    background: linear-gradient(135deg, #66fcf1 0%, #45a29e 100%);
    color: #0b0c10;
    font-weight: 800;
    font-size: 0.75rem;
    padding: 0.25rem 0.5rem;
    border-radius: 12px;
    display: inline-block;
    width: fit-content;
    margin-bottom: 0.6rem;
}

.rec-meta {
    font-size: 0.8rem;
    color: #c5c6c7;
    border-top: 1px solid #0b0c10;
    padding-top: 0.5rem;
    margin-top: auto;
}

.rec-genres {
    margin: 0.4rem 0;
}

.genre-badge {
    background-color: #0b0c10;
    color: #66fcf1;
    border: 1px solid #45a29e;
    padding: 0.1rem 0.35rem;
    border-radius: 4px;
    font-size: 0.7rem;
    display: inline-block;
    margin-right: 0.25rem;
    margin-bottom: 0.25rem;
}

/* Sidebar styling customizations */
[data-testid="stSidebar"] {
    background-color: #1f2833;
    border-right: 1px solid #45a29e;
}

[data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
    color: #ffffff;
    font-family: 'Outfit', sans-serif;
}

/* Custom CSS to style standard Streamlit elements */
.stButton>button {
    background-color: #45a29e;
    color: #0b0c10;
    font-weight: 600;
    border: 1px solid #66fcf1;
    border-radius: 8px;
    transition: all 0.2s ease;
}

.stButton>button:hover {
    background-color: #66fcf1;
    box-shadow: 0 0 10px rgba(102, 252, 241, 0.4);
    color: #0b0c10;
    border-color: #66fcf1;
}

.stButton>button:focus {
    color: #0b0c10;
    border-color: #66fcf1;
}

/* Watchlist item styling */
.watchlist-item {
    background-color: #0b0c10;
    border-left: 3px solid #66fcf1;
    padding: 0.5rem 0.8rem;
    margin-bottom: 0.5rem;
    border-radius: 0 4px 4px 0;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

</style>
""", unsafe_allow_html=True)

# Helper functions
def format_currency(val):
    if val >= 1e9:
        return f"${val/1e9:.1f}B"
    elif val >= 1e6:
        return f"${val/1e6:.1f}M"
    elif val > 0:
        return f"${val:,.0f}"
    else:
        return "N/A"

def format_runtime(minutes):
    if minutes == 0:
        return "N/A"
    hours = int(minutes // 60)
    mins = int(minutes % 60)
    if hours > 0:
        return f"{hours}h {mins}m"
    return f"{mins}m"

# Instantiate and cache the recommender
@st.cache_resource
def load_recommender():
    recommender = MovieRecommender()
    recommender.load_and_preprocess()
    return recommender

try:
    with st.spinner("🎬 Loading cinematic data and computing recommendations..."):
        recommender = load_recommender()
except Exception as e:
    st.error(f"Error loading datasets. Please make sure `data/tmdb_5000_movies.csv` and `data/tmdb_5000_credits.csv` exist. Details: {e}")
    st.stop()

# Initialize session state variables
if 'watchlist' not in st.session_state:
    st.session_state.watchlist = []
if 'selected_movie' not in st.session_state:
    st.session_state.selected_movie = "The Dark Knight"

# App Header Banner
st.markdown("""
<div class="header-container">
    <div class="header-title">CINEMATIC MATCH</div>
    <div class="header-subtitle">Advanced Content-Based Movie Recommendation Engine</div>
</div>
""", unsafe_allow_html=True)

# Sidebar layout
with st.sidebar:
    st.image("https://img.icons8.com/color/96/movie-projector.png", width=80)
    st.title("My Dashboard")
    
    # Render Stats
    stats = recommender.get_stats()
    st.markdown("### Database Metrics")
    
    col_stat1, col_stat2 = st.columns(2)
    with col_stat1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{stats['total_movies']}</div>
            <div class="metric-lbl">Total Movies</div>
        </div>
        """, unsafe_allow_html=True)
    with col_stat2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{stats['total_genres']}</div>
            <div class="metric-lbl">Genres</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.markdown(f"""
    <div class="metric-card" style="margin-top: 10px;">
        <div class="metric-val">⭐ {stats['avg_rating']}</div>
        <div class="metric-lbl">Avg Vote Rating</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Watchlist Panel
    st.markdown("---")
    st.markdown("### 📦 My Watchlist")
    
    if not st.session_state.watchlist:
        st.info("Your watchlist is empty. Search for movies in the recommender and add them here to generate personalized watchlist recommendations!")
    else:
        for movie_title in st.session_state.watchlist:
            col_wl_title, col_wl_btn = st.columns([4, 1])
            with col_wl_title:
                st.markdown(f"""
                <div class="watchlist-item">
                    <span style="font-size:0.9rem; font-weight:500; white-space:nowrap; overflow:hidden; text-overflow:ellipsis;">{movie_title}</span>
                </div>
                """, unsafe_allow_html=True)
            with col_wl_btn:
                # Use a small trash icon / remove button
                if st.button("🗑️", key=f"del_{movie_title}"):
                    st.session_state.watchlist.remove(movie_title)
                    st.rerun()
                    
        # Add clear all button
        if st.button("🧹 Clear Watchlist"):
            st.session_state.watchlist = []
            st.rerun()

# Main Application Tabs
tab_recommender, tab_genre, tab_watchlist_rec, tab_insights = st.tabs([
    "🎬 Movie Recommender", 
    "📊 Genre Explorer", 
    "📦 Watchlist Engine",
    "📈 Dataset Insights"
])

# ================= TAB 1: MOVIE RECOMMENDER =================
with tab_recommender:
    st.markdown("### Search & Discover")
    
    # Movie dropdown selector with search autocomplete
    movie_list = recommender.df_clean['title'].tolist()
    
    # Bind selector to session state
    try:
        default_index = movie_list.index(st.session_state.selected_movie)
    except ValueError:
        default_index = 0
        
    selected_title = st.selectbox(
        "Start typing a movie title...", 
        movie_list, 
        index=default_index,
        help="Select a movie to retrieve its metadata and compute similar movies"
    )
    
    # Sync selected movie
    st.session_state.selected_movie = selected_title
    
    # Get movie details
    movie_details = recommender.df_clean[recommender.df_clean['title'] == selected_title].iloc[0]
    
    # Render movie details banner
    genres_html = "".join([f'<span class="genre-badge">{g}</span>' for g in movie_details['genres_list']])
    keywords_html = "".join([f'<span class="genre-badge" style="color:#c5c6c7; border-color:#c5c6c7; font-size:0.65rem;">{k}</span>' for k in movie_details['keywords_list'][:10]])
    
    st.markdown(f"""
    <div class="movie-banner">
        <div class="movie-title">{movie_details['title']}</div>
        {f'<div class="movie-tagline">"{movie_details["tagline"]}"</div>' if movie_details['tagline'] else '<div style="margin-top: 10px;"></div>'}
        <div style="margin-bottom: 12px;">{genres_html}</div>
        <p style="font-size: 1rem; line-height: 1.5; color: #ffffff;">{movie_details['overview']}</p>
        <div style="margin-top: 10px; margin-bottom: 5px;">{keywords_html}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # Detail metadata columns
    col_det1, col_det2, col_det3, col_det4, col_det5 = st.columns(5)
    with col_det1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">⭐ {movie_details['vote_average']:.1f}/10</div>
            <div class="metric-lbl">User Rating ({int(movie_details['vote_count']):,} votes)</div>
        </div>
        """, unsafe_allow_html=True)
    with col_det2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{format_runtime(movie_details['runtime'])}</div>
            <div class="metric-lbl">Runtime</div>
        </div>
        """, unsafe_allow_html=True)
    with col_det3:
        try:
            rel_year = datetime.datetime.strptime(movie_details['release_date'], "%Y-%m-%d").year
        except:
            rel_year = "N/A"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{rel_year}</div>
            <div class="metric-lbl">Release Year</div>
        </div>
        """, unsafe_allow_html=True)
    with col_det4:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{format_currency(movie_details['budget'])}</div>
            <div class="metric-lbl">Budget</div>
        </div>
        """, unsafe_allow_html=True)
    with col_det5:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-val">{format_currency(movie_details['revenue'])}</div>
            <div class="metric-lbl">Revenue</div>
        </div>
        """, unsafe_allow_html=True)
        
    st.write("")
    
    # Cast & Crew details
    director = movie_details['director_list'][0] if movie_details['director_list'] else "N/A"
    cast_members = ", ".join(movie_details['cast_list']) if movie_details['cast_list'] else "N/A"
    
    col_cc1, col_cc2 = st.columns([1, 2])
    with col_cc1:
        st.markdown(f"**🎬 Director:** {director}")
    with col_cc2:
        st.markdown(f"**🎭 Top Cast:** {cast_members}")
        
    st.write("")
    
    # Watchlist action buttons
    col_act1, col_act2 = st.columns([1, 4])
    with col_act1:
        if selected_title in st.session_state.watchlist:
            if st.button("❌ Remove Watchlist", key="rm_main"):
                st.session_state.watchlist.remove(selected_title)
                st.rerun()
        else:
            if st.button("➕ Add to Watchlist", key="add_main"):
                st.session_state.watchlist.append(selected_title)
                st.rerun()
                
    st.markdown("---")
    st.markdown("### 🍿 Because you liked this, we recommend...")
    
    # Calculate recommendations
    recs = recommender.get_recommendations(selected_title, top_n=10)
    
    if recs.empty:
        st.info("No recommendations found for this movie.")
    else:
        # Display recommendations in 2 rows of 5 columns
        row1_cols = st.columns(5)
        row2_cols = st.columns(5)
        all_cols = row1_cols + row2_cols
        
        for i, rec in enumerate(recs.itertuples()):
            with all_cols[i]:
                rec_genres_html = "".join([f'<span class="genre-badge">{g}</span>' for g in rec.genres_list[:3]])
                try:
                    rec_year = datetime.datetime.strptime(rec.release_date, "%Y-%m-%d").year
                except:
                    rec_year = "N/A"
                    
                st.markdown(f"""
                <div class="rec-card">
                    <div>
                        <div class="rec-match-badge">🔥 {rec.match_score}% Match</div>
                        <div class="rec-title">{rec.title}</div>
                        <div class="rec-genres">{rec_genres_html}</div>
                    </div>
                    <div class="rec-meta">
                        <div style="display:flex; justify-content:space-between;">
                            <span>⭐ {rec.vote_average:.1f}/10</span>
                            <span>📅 {rec_year}</span>
                        </div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Dynamic action button to view details
                if st.button("🔍 Details", key=f"view_{rec.id}"):
                    st.session_state.selected_movie = rec.title
                    st.rerun()

# ================= TAB 2: GENRE EXPLORER =================
with tab_genre:
    st.markdown("### 📊 Explore by Genre")
    st.write("Toggle multiple genres below to find top-rated and highly popular movies matching your tastes.")
    
    # Multi-select genres
    selected_genres = st.multiselect(
        "Choose Genres:",
        recommender.genres_list,
        default=["Action", "Science Fiction"],
        help="Select one or more genres to list corresponding highest weighted rating movies"
    )
    
    if not selected_genres:
        st.warning("Please select at least one genre to explore movies.")
    else:
        st.markdown(f"#### Top recommendations for: {', '.join(selected_genres)}")
        
        genre_recs = recommender.get_top_by_genre(selected_genres, top_n=10)
        
        if genre_recs.empty:
            st.info("No movies found matching these genres.")
        else:
            # Display results in tabular / card format
            for i, movie in enumerate(genre_recs.itertuples()):
                g_list_html = "".join([f'<span class="genre-badge">{g}</span>' for g in movie.genres_list])
                try:
                    m_year = datetime.datetime.strptime(movie.release_date, "%Y-%m-%d").year
                except:
                    m_year = "N/A"
                    
                col_g1, col_g2 = st.columns([4, 1])
                with col_g1:
                    st.markdown(f"""
                    <div style="background-color:#1f2833; border-radius:8px; border-left:4px solid #66fcf1; padding:1rem; margin-bottom:0.8rem;">
                        <span style="font-family:'Outfit', sans-serif; font-size:1.3rem; font-weight:700; color:#ffffff;">{movie.title}</span>
                        <span style="color:#c5c6c7; font-size:0.9rem; margin-left:10px;">({m_year})</span>
                        <div style="margin: 5px 0;">{g_list_html}</div>
                        <p style="font-size:0.9rem; margin-bottom:0; color:#c5c6c7;">{movie.overview}</p>
                    </div>
                    """, unsafe_allow_html=True)
                with col_g2:
                    st.markdown(f"""
                    <div class="metric-card" style="margin-bottom:5px;">
                        <div class="metric-val" style="font-size:1.3rem;">⭐ {movie.vote_average:.1f}</div>
                        <div class="metric-lbl">Rating</div>
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button("🔍 Explore", key=f"gen_{movie.id}"):
                        st.session_state.selected_movie = movie.title
                        st.rerun()

# ================= TAB 3: SMART WATCHLIST ENGINE =================
with tab_watchlist_rec:
    st.markdown("### 🔮 Combined Watchlist Recommendations")
    st.write("""
    This advanced recommender analyzes **all the movies currently in your Watchlist**, creates an aggregate 
    user profile vector, and calculates the similarity against the rest of the database. 
    This provides highly customized recommendations based on your overall viewing preferences.
    """)
    
    if not st.session_state.watchlist:
        st.warning("⚠️ Your watchlist is empty. Please add some movies to your watchlist first using the 'Movie Recommender' tab!")
    else:
        st.success(f"Watchlist contains {len(st.session_state.watchlist)} movie(s): {', '.join(st.session_state.watchlist)}")
        
        with st.spinner("🔮 Aggregating profile and searching recommendations..."):
            wl_recs = recommender.get_watchlist_recommendations(st.session_state.watchlist, top_n=10)
            
        if wl_recs.empty:
            st.info("No recommendations generated. Add more movies to your watchlist.")
        else:
            st.markdown("#### Suggested for your Watchlist:")
            
            # Show in 2 rows of 5 columns
            wl_row1_cols = st.columns(5)
            wl_row2_cols = st.columns(5)
            wl_cols = wl_row1_cols + wl_row2_cols
            
            for idx, rec in enumerate(wl_recs.itertuples()):
                with wl_cols[idx]:
                    rec_genres_html = "".join([f'<span class="genre-badge">{g}</span>' for g in rec.genres_list[:3]])
                    try:
                        rec_year = datetime.datetime.strptime(rec.release_date, "%Y-%m-%d").year
                    except:
                        rec_year = "N/A"
                        
                    st.markdown(f"""
                    <div class="rec-card">
                        <div>
                            <div class="rec-match-badge" style="background:linear-gradient(135deg, #d800ff 0%, #45a29e 100%);">🔥 {rec.match_score}% Match</div>
                            <div class="rec-title">{rec.title}</div>
                            <div class="rec-genres">{rec_genres_html}</div>
                        </div>
                        <div class="rec-meta">
                            <div style="display:flex; justify-content:space-between;">
                                <span>⭐ {rec.vote_average:.1f}/10</span>
                                <span>📅 {rec_year}</span>
                            </div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button("🔍 Details", key=f"wl_rec_{rec.id}"):
                        st.session_state.selected_movie = rec.title
                        st.rerun()

# ================= TAB 4: INSIGHTS & STATS =================
with tab_insights:
    st.markdown("### 📈 Database & Genre Insights")
    st.write("Explore trends and distributions across the 5000 movies in our TMDB dataset.")
    
    col_ins1, col_ins2 = st.columns(2)
    
    with col_ins1:
        st.markdown("#### 🎬 Top 10 Highest-Grossing Movies")
        top_grossing = recommender.df_clean.sort_values(by='revenue', ascending=False).head(10)
        
        # Streamlit bar chart
        chart_data1 = pd.DataFrame({
            'Revenue (USD)': top_grossing['revenue'] / 1e6,
            'Movie Title': top_grossing['title']
        }).set_index('Movie Title')
        
        st.bar_chart(chart_data1, color='#66fcf1')
        
    with col_ins2:
        st.markdown("#### 🔥 Top 10 Most Popular Movies")
        top_pop = recommender.df_clean.sort_values(by='popularity', ascending=False).head(10)
        
        chart_data2 = pd.DataFrame({
            'Popularity Index': top_pop['popularity'],
            'Movie Title': top_pop['title']
        }).set_index('Movie Title')
        
        st.bar_chart(chart_data2, color='#45a29e')
        
    st.markdown("---")
    
    col_ins3, col_ins4 = st.columns(2)
    
    with col_ins3:
        st.markdown("#### 📅 Release Year Distribution")
        # Extract years and count
        recommender.df_clean['release_year'] = pd.to_datetime(recommender.df_clean['release_date'], errors='coerce').dt.year
        year_counts = recommender.df_clean['release_year'].value_counts().sort_index()
        # Filter years after 1960 for readability
        year_counts = year_counts[year_counts.index >= 1960]
        
        chart_data3 = pd.DataFrame({
            'Movies Released': year_counts
        })
        st.line_chart(chart_data3, color='#66fcf1')
        
    with col_ins4:
        st.markdown("#### 🏷️ Most Common Genres")
        # Get count of each genre
        genre_flat_list = [g for sublist in recommender.df_clean['genres_list'] for g in sublist]
        genre_series = pd.Series(genre_flat_list).value_counts().head(12)
        
        chart_data4 = pd.DataFrame({
            'Number of Movies': genre_series
        })
        st.bar_chart(chart_data4, color='#9b5de5')

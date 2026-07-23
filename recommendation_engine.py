import pandas as pd
import numpy as np
import json
import ast
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class MovieRecommender:
    def __init__(self, movies_path='data/tmdb_5000_movies.csv', credits_path='data/tmdb_5000_credits.csv'):
        self.movies_path = movies_path
        self.credits_path = credits_path
        self.df = None
        self.cosine_sim = None
        self.indices = None
        self.genres_list = []
        
    def load_and_preprocess(self):
        # Load datasets
        movies = pd.read_csv(self.movies_path)
        credits = pd.read_csv(self.credits_path)
        
        # Clean columns and merge
        credits = credits.rename(columns={'movie_id': 'id'})
        self.df = movies.merge(credits, on='id', suffixes=('', '_credits'))
        
        # Clean column names
        if 'title_credits' in self.df.columns:
            self.df.drop(columns=['title_credits'], inplace=True)
            
        # Fill missing values
        self.df['overview'] = self.df['overview'].fillna('')
        self.df['tagline'] = self.df['tagline'].fillna('')
        self.df['runtime'] = self.df['runtime'].fillna(0)
        self.df['release_date'] = self.df['release_date'].fillna('1900-01-01')
        
        # Parse JSON fields
        self.df['genres_list'] = self.df['genres'].apply(self._parse_features)
        self.df['keywords_list'] = self.df['keywords'].apply(self._parse_features)
        self.df['cast_list'] = self.df['cast'].apply(self._parse_cast)
        self.df['director_list'] = self.df['crew'].apply(self._parse_director)
        
        # Extract all unique genres
        all_genres = set()
        for genres in self.df['genres_list']:
            all_genres.update(genres)
        self.genres_list = sorted(list(all_genres))
        
        # Clean features (lowercase, strip spaces to create single tokens for actors/directors/genres)
        self.df['genres_clean'] = self.df['genres_list'].apply(self._clean_features)
        self.df['keywords_clean'] = self.df['keywords_list'].apply(self._clean_features)
        self.df['cast_clean'] = self.df['cast_list'].apply(self._clean_features)
        self.df['director_clean'] = self.df['director_list'].apply(self._clean_features)
        
        # Create metadata soup
        self.df['soup'] = self.df.apply(self._create_soup, axis=1)
        
        # Calculate TF-IDF matrix
        tfidf = TfidfVectorizer(stop_words='english')
        tfidf_matrix = tfidf.fit_transform(self.df['soup'])
        
        # Calculate Cosine Similarity
        self.cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
        
        # Map movie titles to indices
        # We drop duplicate titles to avoid issues, keeping the first
        self.df_clean = self.df.drop_duplicates(subset='title').reset_index(drop=True)
        self.indices = pd.Series(self.df_clean.index, index=self.df_clean['title']).drop_duplicates()
        
        # Re-align cosine similarity for clean dataframe
        tfidf_matrix_clean = tfidf.fit_transform(self.df_clean['soup'])
        self.cosine_sim = cosine_similarity(tfidf_matrix_clean, tfidf_matrix_clean)
        
        # Add IMDB weighted rating formula columns
        # TMDB formula: (v / (v+m) * R) + (m / (v+m) * C)
        # v = vote_count
        # m = minimum votes required to be in the chart (we'll use 90th percentile)
        # R = vote_average
        # C = mean vote across whole report
        v = self.df_clean['vote_count']
        R = self.df_clean['vote_average']
        C = R.mean()
        m = v.quantile(0.90)
        
        self.df_clean['weighted_rating'] = (v / (v + m) * R) + (m / (v + m) * C)
        
        return self.df_clean

    def _parse_features(self, x):
        try:
            return [item['name'] for item in ast.literal_eval(x)]
        except:
            return []

    def _parse_cast(self, x):
        try:
            cast_list = ast.literal_eval(x)
            # Take top 3 actors
            return [item['name'] for item in cast_list[:3]]
        except:
            return []

    def _parse_director(self, x):
        try:
            crew_list = ast.literal_eval(x)
            for item in crew_list:
                if item['job'] == 'Director':
                    return [item['name']]
            return []
        except:
            return []

    def _clean_features(self, x):
        if isinstance(x, list):
            return [str.lower(i.replace(" ", "")) for i in x]
        return []

    def _create_soup(self, x):
        # We give more weight to director and genres by repeating them in the soup
        director = ' '.join(x['director_clean'] * 2)
        genres = ' '.join(x['genres_clean'] * 2)
        keywords = ' '.join(x['keywords_clean'])
        cast = ' '.join(x['cast_clean'])
        overview = x['overview']
        tagline = x['tagline']
        return f"{genres} {keywords} {cast} {director} {overview} {tagline}"

    def get_recommendations(self, title, top_n=10):
        if title not in self.indices:
            return pd.DataFrame()
            
        idx = self.indices[title]
        
        # Get pairwise similarity scores
        sim_scores = list(enumerate(self.cosine_sim[idx]))
        
        # Sort by similarity
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Get top elements (excluding the movie itself, which is at index 0)
        sim_scores = sim_scores[1:top_n+1]
        
        movie_indices = [i[0] for i in sim_scores]
        match_percentages = [round(i[1] * 100, 1) for i in sim_scores]
        
        # Return dataframe of recommended movies with similarity scores
        result = self.df_clean.iloc[movie_indices].copy()
        result['match_score'] = match_percentages
        
        return result

    def get_watchlist_recommendations(self, watchlist_titles, top_n=10):
        """
        Aggregate user profile from multiple watchlist movies and recommend based on aggregate similarity
        """
        valid_indices = [self.indices[title] for title in watchlist_titles if title in self.indices]
        if not valid_indices:
            return pd.DataFrame()
            
        # Average similarity vector for all movies in watchlist
        avg_sim_vector = np.mean(self.cosine_sim[valid_indices], axis=0)
        
        # Get pairwise similarity scores
        sim_scores = list(enumerate(avg_sim_vector))
        
        # Sort by similarity
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        
        # Exclude movies that are already in the watchlist
        sim_scores = [score for score in sim_scores if score[0] not in valid_indices]
        
        # Take top_n
        sim_scores = sim_scores[:top_n]
        
        movie_indices = [i[0] for i in sim_scores]
        match_percentages = [round(i[1] * 100, 1) for i in sim_scores]
        
        result = self.df_clean.iloc[movie_indices].copy()
        result['match_score'] = match_percentages
        
        return result

    def get_top_by_genre(self, selected_genres, top_n=10):
        """
        Filter movies by selected genres, sort by weighted rating
        """
        if not selected_genres:
            return pd.DataFrame()
            
        # Filter movies where genres_list contains any of the selected genres
        mask = self.df_clean['genres_list'].apply(lambda x: any(g in x for g in selected_genres))
        filtered = self.df_clean[mask]
        
        # Sort by weighted rating and popularity
        return filtered.sort_values(by=['weighted_rating', 'popularity'], ascending=False).head(top_n)

    def get_stats(self):
        """
        Return some interesting database stats
        """
        stats = {
            'total_movies': len(self.df_clean),
            'avg_rating': round(self.df_clean['vote_average'].mean(), 2),
            'total_genres': len(self.genres_list),
            'max_revenue_movie': self.df_clean.loc[self.df_clean['revenue'].idxmax()]['title'],
            'max_budget_movie': self.df_clean.loc[self.df_clean['budget'].idxmax()]['title']
        }
        return stats

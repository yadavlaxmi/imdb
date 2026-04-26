"""
Script to generate movie_list.pkl and similarity.pkl files from TMDB dataset.
This script should be run before using the Streamlit app.

Required files:
- tmdb_5000_movies.csv
- tmdb_5000_credits.csv

Place these files in the 'data' directory or update the paths below.
"""

import pandas as pd
import numpy as np
import ast
import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

def convert(text):
    """Convert JSON string to list of names"""
    L = []
    try:
        for i in ast.literal_eval(text):
            L.append(i['name'])
    except:
        pass
    return L

def fetch_director(text):
    """Extract director name from crew JSON"""
    L = []
    try:
        for i in ast.literal_eval(text):
            if i['job'] == 'Director':
                L.append(i['name'])
    except:
        pass
    return L

def collapse(L):
    """Remove spaces from list items"""
    L1 = []
    for i in L:
        L1.append(i.replace(" ", ""))
    return L1

def generate_models(movies_csv_path='data/tmdb_5000_movies.csv', 
                    credits_csv_path='data/tmdb_5000_credits.csv',
                    output_dir='model'):
    """Generate and save model files"""
    
    print("Loading datasets...")
    # Try different possible locations
    possible_movie_paths = [
        movies_csv_path,
        'tmdb_5000_movies.csv',
        '../input/tmdb-movie-metadata/tmdb_5000_movies.csv'
    ]
    possible_credits_paths = [
        credits_csv_path,
        'tmdb_5000_credits.csv',
        '../input/tmdb-movie-metadata/tmdb_5000_credits.csv'
    ]
    
    movies = None
    credits = None
    
    for path in possible_movie_paths:
        if os.path.exists(path):
            movies = pd.read_csv(path)
            print(f"Loaded movies from: {path}")
            break
    
    for path in possible_credits_paths:
        if os.path.exists(path):
            credits = pd.read_csv(path)
            print(f"Loaded credits from: {path}")
            break
    
    if movies is None or credits is None:
        print("Error: Could not find dataset files.")
        print("Please ensure tmdb_5000_movies.csv and tmdb_5000_credits.csv exist.")
        print("You can place them in:")
        print("  - data/ directory")
        print("  - Current directory")
        print("  - Or update the paths in this script")
        return False
    
    print("Merging datasets...")
    movies = movies.merge(credits, on='title')
    
    print("Processing data...")
    movies = movies[['movie_id', 'title', 'overview', 'genres', 'keywords', 'cast', 'crew']]
    movies.dropna(inplace=True)
    
    movies['genres'] = movies['genres'].apply(convert)
    movies['keywords'] = movies['keywords'].apply(convert)
    movies['cast'] = movies['cast'].apply(convert)
    movies['cast'] = movies['cast'].apply(lambda x: x[0:3])  # Take top 3 cast members
    movies['crew'] = movies['crew'].apply(fetch_director)
    
    movies['cast'] = movies['cast'].apply(collapse)
    movies['crew'] = movies['crew'].apply(collapse)
    movies['genres'] = movies['genres'].apply(collapse)
    movies['keywords'] = movies['keywords'].apply(collapse)
    
    movies['overview'] = movies['overview'].apply(lambda x: x.split())
    movies['tags'] = movies['overview'] + movies['genres'] + movies['keywords'] + movies['cast'] + movies['crew']
    
    new = movies.drop(columns=['overview', 'genres', 'keywords', 'cast', 'crew'])
    new['tags'] = new['tags'].apply(lambda x: " ".join(x))
    
    print("Creating vectorizer...")
    cv = CountVectorizer(max_features=5000, stop_words='english')
    vector = cv.fit_transform(new['tags']).toarray()
    
    print("Calculating similarity matrix...")
    similarity = cosine_similarity(vector)
    
    print("Saving model files...")
    os.makedirs(output_dir, exist_ok=True)
    
    movie_list_path = os.path.join(output_dir, 'movie_list.pkl')
    similarity_path = os.path.join(output_dir, 'similarity.pkl')
    
    pickle.dump(new, open(movie_list_path, 'wb'))
    pickle.dump(similarity, open(similarity_path, 'wb'))
    
    print(f"Model files saved successfully!")
    print(f"  - {movie_list_path}")
    print(f"  - {similarity_path}")
    print(f"\nTotal movies in dataset: {len(new)}")
    
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("Movie Recommender Model Generator")
    print("=" * 50)
    success = generate_models()
    if success:
        print("\n✓ Model generation completed successfully!")
        print("You can now run the Streamlit app with: streamlit run app.py")
    else:
        print("\n✗ Model generation failed. Please check the error messages above.")


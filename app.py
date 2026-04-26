import pickle
import os
import streamlit as st
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

def fetch_poster(movie_id):
    """Fetch poster URL for a movie ID with shorter timeout"""
    try:
        url = "https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US".format(movie_id)
        data = requests.get(url, timeout=2)  # Reduced timeout to 2 seconds
        data.raise_for_status()
        data = data.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        return None
    except:
        return None

def fetch_posters_parallel(movie_ids):
    """Fetch multiple posters in parallel"""
    posters = {}
    with ThreadPoolExecutor(max_workers=5) as executor:
        future_to_id = {executor.submit(fetch_poster, mid): mid for mid in movie_ids}
        for future in as_completed(future_to_id):
            movie_id = future_to_id[future]
            try:
                posters[movie_id] = future.result()
            except:
                posters[movie_id] = None
    return posters

def recommend(movie, fetch_posters=True):
    """Get movie recommendations. Returns names and optionally posters."""
    try:
        movie_matches = movies[movies['title'] == movie]
        if movie_matches.empty:
            st.error(f"Movie '{movie}' not found in the database.")
            return [], []
        
        index = movie_matches.index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        recommended_movie_names = []
        recommended_movie_ids = []
        
        # Get top 5 recommendations
        for i in distances[1:6]:
            movie_title = movies.iloc[i[0]].title
            movie_id = movies.iloc[i[0]].movie_id
            recommended_movie_names.append(movie_title)
            recommended_movie_ids.append(movie_id)
        
        # Fetch posters in parallel if requested
        recommended_movie_posters = [None] * len(recommended_movie_names)
        if fetch_posters:
            posters_dict = fetch_posters_parallel(recommended_movie_ids)
            recommended_movie_posters = [posters_dict.get(mid) for mid in recommended_movie_ids]
        
        return recommended_movie_names, recommended_movie_posters
    except Exception as e:
        st.error(f"Error generating recommendations: {str(e)}")
        return [], []


st.header('Movie Recommender System')

# Load model files with error handling
try:
    model_dir = 'model'
    movie_list_path = os.path.join(model_dir, 'movie_list.pkl')
    similarity_path = os.path.join(model_dir, 'similarity.pkl')
    
    if not os.path.exists(movie_list_path) or not os.path.exists(similarity_path):
        st.error("Model files not found! Please ensure 'model/movie_list.pkl' and 'model/similarity.pkl' exist.")
        st.stop()
    
    movies = pickle.load(open(movie_list_path, 'rb'))
    similarity = pickle.load(open(similarity_path, 'rb'))
except FileNotFoundError as e:
    st.error(f"Model file not found: {str(e)}")
    st.stop()
except Exception as e:
    st.error(f"Error loading model files: {str(e)}")
    st.stop()

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

# Add option to skip poster loading for faster results
load_posters = st.checkbox("Load movie posters", value=True, help="Uncheck for faster loading (recommendations will still show)")

if st.button('Show Recommendation'):
    # Get recommendations quickly (without posters first)
    with st.spinner('Finding recommendations...'):
        recommended_movie_names, _ = recommend(selected_movie, fetch_posters=False)
    
    if not recommended_movie_names:
        st.warning("No recommendations available. Please try another movie.")
    else:
        st.success(f"Found {len(recommended_movie_names)} recommendations!")
        
        # Get movie IDs for poster fetching
        movie_matches = movies[movies['title'] == selected_movie]
        index = movie_matches.index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        movie_ids = [movies.iloc[i[0]].movie_id for i in distances[1:6]]
        
        # Display recommendations immediately
        num_recommendations = len(recommended_movie_names)
        cols = st.columns(min(num_recommendations, 5))
        
        # Show movie titles first with clickable links
        for i, col in enumerate(cols):
            if i < num_recommendations:
                with col:
                    movie_id = movie_ids[i]
                    tmdb_url = f"https://www.themoviedb.org/movie/{movie_id}"
                    # Create clickable link using markdown
                    st.markdown(f"### [{recommended_movie_names[i]}]({tmdb_url})")
                    # Add a button-style link that opens in new tab
                    st.markdown(f'<a href="{tmdb_url}" target="_blank" style="text-decoration: none;"><button style="background-color: #FF4B4B; color: white; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; font-size: 12px;">🔗 View on TMDB</button></a>', unsafe_allow_html=True)
        
        # Then fetch posters in parallel if requested
        if load_posters:
            with st.spinner('Loading posters (this may take a few seconds)...'):
                posters_dict = fetch_posters_parallel(movie_ids)
                recommended_movie_posters = [posters_dict.get(mid) for mid in movie_ids]
            
            # Update with posters
            for i, col in enumerate(cols):
                if i < num_recommendations:
                    with col:
                        if recommended_movie_posters[i]:
                            try:
                                # Make poster clickable - wrap in link
                                movie_id = movie_ids[i]
                                tmdb_url = f"https://www.themoviedb.org/movie/{movie_id}"
                                # Use HTML to make image clickable
                                st.markdown(
                                    f'<div style="text-align: center;"><a href="{tmdb_url}" target="_blank" style="display: inline-block;">'
                                    f'<img src="{recommended_movie_posters[i]}" style="width:100%; cursor:pointer; border: 2px solid transparent; transition: border 0.3s;" '
                                    f'onmouseover="this.style.border=\'2px solid #FF4B4B\'" '
                                    f'onmouseout="this.style.border=\'2px solid transparent\'" /></a></div>',
                                    unsafe_allow_html=True
                                )
                            except:
                                st.text("⚠️ Poster unavailable")
                        else:
                            st.text("📽️ Poster unavailable")
        else:
            # Show message if posters disabled
            for i, col in enumerate(cols):
                if i < num_recommendations:
                    with col:
                        st.text("📽️ Posters disabled\nfor faster loading")






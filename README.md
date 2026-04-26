# Movie Recommender System - TMDB Dataset

A content-based movie recommender system using cosine similarity, built with Streamlit.

## Features

- Movie recommendations based on content similarity
- Fetches movie posters from TMDB API
- Interactive Streamlit web interface
- Error handling for missing data and API failures

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Download Dataset Files

You need to download the TMDB dataset files. Follow these steps:

#### Option 1: Download from Kaggle (Recommended)

1. **Create a Kaggle Account** (if you don't have one):
   - Go to [https://www.kaggle.com](https://www.kaggle.com)
   - Sign up for a free account

2. **Download Kaggle API** (for easy download):
   - Go to your Kaggle account settings: [https://www.kaggle.com/account](https://www.kaggle.com/account)
   - Scroll down to "API" section
   - Click "Create New Token" - this downloads a `kaggle.json` file
   - Place this file in `~/.kaggle/` directory:
     ```bash
     mkdir -p ~/.kaggle
     mv ~/Downloads/kaggle.json ~/.kaggle/
     chmod 600 ~/.kaggle/kaggle.json
     ```

3. **Install Kaggle CLI**:
   ```bash
   pip install kaggle
   ```

4. **Download the Dataset**:
   ```bash
   kaggle datasets download -d tmdb/tmdb-movie-metadata
   unzip tmdb-movie-metadata.zip
   ```

#### Option 2: Manual Download from Kaggle

1. **Visit the Dataset Page**:
   - Go to: [https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
   - You may need to sign in to Kaggle

2. **Download the Dataset**:
   - Click the "Download" button (top right)
   - This will download a ZIP file named `tmdb-movie-metadata.zip`

3. **Extract the Files**:
   ```bash
   unzip tmdb-movie-metadata.zip
   ```
   Or use your system's file manager to extract the ZIP file

4. **Locate the CSV Files**:
   After extraction, you should have:
   - `tmdb_5000_movies.csv`
   - `tmdb_5000_credits.csv`

#### Option 3: Direct Download Links (if available)

Some alternative sources:
- Check if the dataset is available on other platforms
- Look for direct download links in the dataset description

#### Place the Files

After downloading, place the CSV files in one of these locations:
- `data/` directory (create it if needed):
  ```bash
  mkdir -p data
  mv tmdb_5000_movies.csv data/
  mv tmdb_5000_credits.csv data/
  ```
- Or in the current directory (same folder as `app.py`)
- The `generate_models.py` script will automatically search for them

### 3. Generate Model Files

Run the model generation script to create the required pickle files:

```bash
python3 generate_models.py
```

This will create:
- `model/movie_list.pkl`
- `model/similarity.pkl`

### 4. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser automatically.

## Usage

1. Select a movie from the dropdown menu
2. Click "Show Recommendation" button
3. View 5 recommended movies with their posters

## Project Structure

```
movie-recommender-system-tmdb-dataset/
├── app.py                 # Main Streamlit application
├── generate_models.py     # Script to generate model files from dataset
├── requirements.txt       # Python dependencies
├── model/                 # Directory for model files (created after running generate_models.py)
│   ├── movie_list.pkl
│   └── similarity.pkl
└── README.md
```

## Notes

- The app requires an internet connection to fetch movie posters from TMDB API
- Model files must be generated before running the app
- If model files are missing, the app will display an error message with instructions

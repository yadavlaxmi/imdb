# Step-by-Step Guide: Downloading TMDB Dataset Files

This guide will help you download the required dataset files for the Movie Recommender System.

## Required Files
- `tmdb_5000_movies.csv`
- `tmdb_5000_credits.csv`

---

## Method 1: Using Kaggle API (Easiest)

### Step 1: Create Kaggle Account
1. Visit [https://www.kaggle.com](https://www.kaggle.com)
2. Click "Sign Up" and create a free account
3. Verify your email if required

### Step 2: Get Kaggle API Credentials
1. Log in to your Kaggle account
2. Go to your account settings: [https://www.kaggle.com/account](https://www.kaggle.com/account)
3. Scroll down to the "API" section
4. Click **"Create New Token"** button
5. This will download a file named `kaggle.json`

### Step 3: Setup Kaggle API on Your Computer
```bash
# Create the kaggle directory
mkdir -p ~/.kaggle

# Move the downloaded kaggle.json file to the kaggle directory
# (Adjust the path if your download location is different)
mv ~/Downloads/kaggle.json ~/.kaggle/

# Set proper permissions (important for security)
chmod 600 ~/.kaggle/kaggle.json
```

### Step 4: Install Kaggle CLI
```bash
pip install kaggle
```

### Step 5: Download the Dataset
```bash
# Navigate to your project directory
cd /home/ng/imbd/movie-recommender-system-tmdb-dataset

# Download the dataset
kaggle datasets download -d tmdb/tmdb-movie-metadata

# Extract the ZIP file
unzip tmdb-movie-metadata.zip

# Move files to data directory (optional, but recommended)
mkdir -p data
mv tmdb_5000_movies.csv data/
mv tmdb_5000_credits.csv data/
```

---

## Method 2: Manual Download from Kaggle Website

### Step 1: Visit the Dataset Page
1. Go to: [https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)
2. Sign in to your Kaggle account (create one if needed)

### Step 2: Download the Dataset
1. On the dataset page, look for the **"Download"** button (usually in the top right)
2. Click the download button
3. A ZIP file named `tmdb-movie-metadata.zip` will be downloaded

### Step 3: Extract the ZIP File

**On Linux/Mac:**
```bash
cd ~/Downloads  # or wherever your download folder is
unzip tmdb-movie-metadata.zip
```

**On Windows:**
- Right-click the ZIP file
- Select "Extract All"
- Choose a destination folder

### Step 4: Move Files to Project Directory
```bash
# Navigate to your project
cd /home/ng/imbd/movie-recommender-system-tmdb-dataset

# Create data directory
mkdir -p data

# Move the CSV files (adjust source path as needed)
mv ~/Downloads/tmdb_5000_movies.csv data/
mv ~/Downloads/tmdb_5000_credits.csv data/
```

Or if you prefer to keep them in the current directory:
```bash
mv ~/Downloads/tmdb_5000_movies.csv .
mv ~/Downloads/tmdb_5000_credits.csv .
```

---

## Method 3: Using wget/curl (If Direct Links Available)

Sometimes Kaggle provides direct download links. Check the dataset page for direct links.

```bash
# Example (replace with actual URLs if available)
wget https://example.com/tmdb_5000_movies.csv
wget https://example.com/tmdb_5000_credits.csv
```

---

## Verify Your Files

After downloading, verify that you have the correct files:

```bash
# Check if files exist
ls -lh data/tmdb_5000_movies.csv
ls -lh data/tmdb_5000_credits.csv

# Check file sizes (they should be several MB each)
# Movies file: ~5-10 MB
# Credits file: ~2-5 MB
```

---

## Quick Setup Script

You can also create a simple script to automate the download:

```bash
#!/bin/bash
# download_dataset.sh

# Create data directory
mkdir -p data

# Download using Kaggle API (if installed)
if command -v kaggle &> /dev/null; then
    echo "Downloading dataset using Kaggle API..."
    kaggle datasets download -d tmdb/tmdb-movie-metadata
    unzip tmdb-movie-metadata.zip
    mv tmdb_5000_movies.csv data/
    mv tmdb_5000_credits.csv data/
    rm tmdb-movie-metadata.zip
    echo "Dataset downloaded successfully!"
else
    echo "Kaggle CLI not found. Please use Method 2 (Manual Download)."
fi
```

---

## Troubleshooting

### Issue: "kaggle: command not found"
**Solution:** Install Kaggle CLI: `pip install kaggle`

### Issue: "403 Forbidden" when using Kaggle API
**Solution:** 
- Make sure `kaggle.json` is in `~/.kaggle/` directory
- Check file permissions: `chmod 600 ~/.kaggle/kaggle.json`
- Verify your Kaggle account is verified

### Issue: "Dataset not found"
**Solution:** 
- Make sure you're using the correct dataset name: `tmdb/tmdb-movie-metadata`
- Check if you need to accept the dataset's terms on Kaggle website first

### Issue: Files are corrupted
**Solution:**
- Re-download the files
- Make sure the ZIP file was fully downloaded before extracting

---

## Next Steps

After downloading the files, proceed with:
1. Generate model files: `python3 generate_models.py`
2. Run the app: `streamlit run app.py`

---

## Dataset Information

- **Source:** The Movie Database (TMDB)
- **Dataset Name:** TMDB 5000 Movie Dataset
- **License:** Check Kaggle dataset page for license information
- **Size:** Approximately 5-10 MB for movies file, 2-5 MB for credits file


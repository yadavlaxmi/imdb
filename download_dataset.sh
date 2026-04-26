#!/bin/bash

# Script to download TMDB dataset files
# This script uses Kaggle API to download the dataset

echo "=========================================="
echo "TMDB Dataset Download Script"
echo "=========================================="
echo ""

# Check if kaggle is installed
if ! command -v kaggle &> /dev/null; then
    echo "❌ Kaggle CLI not found!"
    echo ""
    echo "Please install it first:"
    echo "  pip install kaggle"
    echo ""
    echo "Then setup your Kaggle API credentials:"
    echo "  1. Go to https://www.kaggle.com/account"
    echo "  2. Click 'Create New Token'"
    echo "  3. Save kaggle.json to ~/.kaggle/"
    echo "  4. Run: chmod 600 ~/.kaggle/kaggle.json"
    echo ""
    exit 1
fi

# Check if kaggle.json exists
if [ ! -f ~/.kaggle/kaggle.json ]; then
    echo "❌ Kaggle API credentials not found!"
    echo ""
    echo "Please setup your Kaggle API:"
    echo "  1. Go to https://www.kaggle.com/account"
    echo "  2. Click 'Create New Token'"
    echo "  3. Save kaggle.json to ~/.kaggle/"
    echo "  4. Run: chmod 600 ~/.kaggle/kaggle.json"
    echo ""
    exit 1
fi

# Create data directory
echo "📁 Creating data directory..."
mkdir -p data

# Download dataset
echo ""
echo "⬇️  Downloading dataset from Kaggle..."
kaggle datasets download -d tmdb/tmdb-movie-metadata

if [ $? -ne 0 ]; then
    echo "❌ Download failed!"
    echo "Make sure you have accepted the dataset terms on Kaggle website."
    exit 1
fi

# Extract ZIP file
echo ""
echo "📦 Extracting files..."
unzip -q tmdb-movie-metadata.zip

# Move files to data directory
echo ""
echo "📋 Moving files to data directory..."
mv tmdb_5000_movies.csv data/ 2>/dev/null || echo "⚠️  tmdb_5000_movies.csv already exists or not found"
mv tmdb_5000_credits.csv data/ 2>/dev/null || echo "⚠️  tmdb_5000_credits.csv already exists or not found"

# Clean up
echo ""
echo "🧹 Cleaning up..."
rm -f tmdb-movie-metadata.zip

# Verify files
echo ""
echo "✅ Verifying files..."
if [ -f data/tmdb_5000_movies.csv ] && [ -f data/tmdb_5000_credits.csv ]; then
    echo "✅ Dataset files downloaded successfully!"
    echo ""
    echo "Files location:"
    echo "  - data/tmdb_5000_movies.csv"
    echo "  - data/tmdb_5000_credits.csv"
    echo ""
    echo "Next steps:"
    echo "  1. Run: python3 generate_models.py"
    echo "  2. Run: streamlit run app.py"
else
    echo "❌ Some files are missing. Please check the download."
fi


#!/bin/bash
echo "🌱 FarmSpectra | Setup & Launch"

# Go to project root
cd "$(dirname "$0")"

# Check Python
if ! command -v python3 &>/dev/null; then
  echo "❌ Python3 not found. Install via: brew install python"
  exit 1
fi

# Create venv
if [ ! -d "venv" ]; then
  python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip

# Install dependencies
pip install streamlit numpy matplotlib pillow opencv-python

# Run app
echo "🚀 Running Streamlit App"
streamlit run app.py

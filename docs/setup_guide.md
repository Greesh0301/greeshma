# VERIDEX — Setup Guide

## Local Python Setup
1. Navigate to the `VERIDEX/` directory:
   ```bash
   cd VERIDEX
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the Flask server:
   ```bash
   python app.py
   ```
5. Open `http://localhost:5000` in your browser.

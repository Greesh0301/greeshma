# VERIDEX — Digital Identity Forensic & KYC Intelligence

Modular digital identity document inspection, KYC validation, forensic pixel/metadata analysis, and SQLite-backed reporting platform built with HTML, CSS, JavaScript, and Python (Flask + SQLite).

## Key Capabilities
- **Dashboard**: Real-time risk distribution across 10 demo cases (2 High, 4 Medium, 4 Low risk), today-synced timestamps, recent reports table, and quick access links.
- **Document Analysis (Forensic)**: 3 clickable demo cases (1 High, 1 Medium, 1 Low) plus custom document upload with OCR extraction, Error Level Analysis (ELA) heatmap, contrast view, sharpness/noise scoring, and metadata checks.
- **KYC Verification**: Single-box upload workflow with 3 clickable demo cases (1 High, 1 Medium, 1 Low) that reveal verification results after clicking **Validate**.
- **Reports**: Searchable, risk-filterable report browser backed by `database/veridex.db` with tabbed Summary, Extracted Data, Forensic Details, Visual Analysis, and downloadable reports.

## Application entry point
The root URL (`/`) opens `frontend/dashboard.html` directly. There is no `index.html`; both the Node.js launcher and Flask app use the dashboard as the home page.

## Running Locally (Python)
```bash
cd VERIDEX
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Then open `http://localhost:5000`.

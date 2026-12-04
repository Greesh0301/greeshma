# VERIDEX — Project Overview

VERIDEX is a Digital Identity Forensic Intelligence and KYC Verification platform built with modular HTML, CSS, JavaScript, and a Python (Flask + SQLite) backend.

## Architecture
- **Frontend (`frontend/`)**: Multi-page dark navy & cyan interface covering Dashboard (`dashboard.html`), Document Analysis (`forensic_analysis.html`), KYC Verification (`kyc.html`), and Reports (`reports.html`).
- **Backend Routes (`backend/routes/`)**: Blueprints for `/api/dashboard`, `/api/kyc/*`, `/api/forensic/*`, and `/api/reports/*`.
- **Services (`backend/services/`)**: SQLite persistence (`database/veridex.db`), KYC verification, forensic orchestration, and downloadable report generation (`generated_reports/`).
- **Forensic Engine (`backend/forensics/`)**: Preprocessing, OCR extraction, image sharpness/noise/ELA heatmaps, EXIF metadata checks, and tampering risk scoring.

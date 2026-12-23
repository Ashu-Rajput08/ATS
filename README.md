# Matchpoint – ATS Resume Scorer

## Overview

Matchpoint is an NLP-based resume screening application that evaluates applicant resumes against job-specific requirements. It combines TF-IDF vectorization, cosine similarity and rule-based skill matching to generate a weighted compatibility score and identify matched and missing skills.

## Features

- Resume upload in PDF and DOCX formats.
- Job description upload in PDF format.
- Predefined synthetic job profiles.
- Required and preferred skill matching.
- Text similarity and educational qualification analysis.
- Weighted ATS score with detailed breakdown.
- Minimal and responsive user interface.

## Tech Stack

- **Frontend:** HTML5, CSS3, JavaScript
- **Backend:** Python, HTTP Server
- **NLP:** Scikit-learn, TF-IDF, Cosine Similarity
- **Document Processing:** PyMuPDF, python-docx
- **Data Storage:** JSON

## Project Structure

```text
ATS-Website/
├── index.html          # Frontend interface
├── server.py           # Backend and API endpoints
├── scorer.py           # NLP and scoring algorithms
├── resume_parser.py    # Document text extraction
├── jobs.json           # Synthetic job profiles
├── requirements.txt    # Python dependencies
├── START.bat           # Application launcher
└── README.md           # Project documentation
```

## Installation and Execution

```bash
pip install -r requirements.txt
python server.py
```

Open `http://127.0.0.1:8501` in your browser.

Alternatively, Windows users can run `START.bat`.

## Limitations

The application uses a heuristic scoring algorithm rather than a trained predictive model. It does not support image-only scanned PDFs or verify applicant qualifications independently.


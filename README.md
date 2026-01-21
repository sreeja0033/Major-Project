# Search Relevance and Ranking Optimization System

A Flask-based web application that implements a search system with TF-IDF vectorization and cosine similarity for relevance ranking.

## Features

- **Search Interface**: Search through documents using natural language queries
- **Relevance Ranking**: Results are ranked by relevance score using TF-IDF and cosine similarity
- **Admin Panel**: Upload and manage documents through a simple admin interface

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Access the Application**
   - Main Search Page: http://127.0.0.1:5000/
   - Admin Panel: http://127.0.0.1:5000/admin

## Usage

1. **Adding Documents**: Go to the Admin Panel and add documents with a title and content
2. **Searching**: Use the main page to search for documents. Results will be ranked by relevance score
3. **Viewing Results**: Search results display the document title, content, and relevance score

## Technical Details

- **Backend**: Flask (Python)
- **Database**: SQLite (stored in `data/search.db`)
- **Search Algorithm**: TF-IDF Vectorization + Cosine Similarity
- **Dependencies**: Flask, scikit-learn, pandas, numpy, nltk

## Project Structure

```
project_20/
├── app.py              # Main Flask application
├── database.py         # Database initialization and connection
├── model.py            # Search model with TF-IDF ranking
├── requirements.txt    # Python dependencies
├── data/               # Database directory (auto-created)
├── templates/          # HTML templates
│   ├── index.html     # Search page
│   └── admin.html     # Admin panel
└── static/            # Static files
    └── style.css      # Stylesheet
```

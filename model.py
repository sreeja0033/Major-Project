import sqlite3
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from database import get_connection

def fetch_documents():
    conn = get_connection()
    try:
        df = pd.read_sql_query("SELECT * FROM documents", conn)
        return df
    except Exception as e:
        print(f"Error fetching documents: {e}")
        return pd.DataFrame()
    finally:
        conn.close()

def search(query):
    try:
        if not query or not query.strip():
            return []
        
        df = fetch_documents()

        if df.empty:
            return []

        # Handle None values in title or content
        df["title"] = df["title"].fillna("")
        df["content"] = df["content"].fillna("")
        
        documents = df["title"] + " " + df["content"]

        vectorizer = TfidfVectorizer(stop_words="english")
        doc_vectors = vectorizer.fit_transform(documents)

        query_vector = vectorizer.transform([query])
        scores = cosine_similarity(query_vector, doc_vectors)[0]

        df["score"] = scores
        results = df.sort_values(by="score", ascending=False)

        return results[results["score"] > 0].to_dict(orient="records")
    except Exception as e:
        print(f"Error in search: {e}")
        return []

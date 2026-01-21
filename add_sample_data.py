"""Script to add sample documents for testing search functionality"""
from database import get_connection

def add_sample_documents():
    conn = get_connection()
    cursor = conn.cursor()
    
    sample_documents = [
        ("Python Programming", "Python is a high-level programming language known for its simplicity and readability. It's widely used in web development, data science, machine learning, and automation."),
        ("Machine Learning Basics", "Machine learning is a subset of artificial intelligence that enables computers to learn from data without being explicitly programmed. Common algorithms include neural networks, decision trees, and support vector machines."),
        ("Web Development", "Web development involves creating websites and web applications. Frontend development uses HTML, CSS, and JavaScript, while backend development uses server-side languages like Python, Node.js, or PHP."),
        ("Data Science", "Data science combines statistics, programming, and domain expertise to extract insights from data. It involves data collection, cleaning, analysis, and visualization using tools like pandas, numpy, and matplotlib."),
        ("Flask Framework", "Flask is a lightweight Python web framework that makes it easy to build web applications. It's known for its simplicity and flexibility, allowing developers to choose their own tools and libraries."),
        ("Search Algorithms", "Search algorithms are methods for finding specific items in a data structure. Common types include linear search, binary search, and hash-based search. Relevance ranking improves search results quality."),
        ("Database Management", "Databases store and organize data efficiently. SQL databases like MySQL and PostgreSQL use structured queries, while NoSQL databases like MongoDB offer more flexibility for unstructured data."),
        ("API Development", "APIs (Application Programming Interfaces) allow different software systems to communicate. RESTful APIs use HTTP methods like GET, POST, PUT, and DELETE to perform operations on resources."),
        ("Version Control", "Version control systems like Git help developers track changes to code over time. They enable collaboration, branching, merging, and reverting to previous versions when needed."),
        ("Software Testing", "Software testing ensures code quality and functionality. Types include unit tests, integration tests, and end-to-end tests. Testing helps catch bugs early in the development process.")
    ]
    
    # Clear existing documents (optional - comment out if you want to keep existing data)
    # cursor.execute("DELETE FROM documents")
    
    # Insert sample documents
    cursor.executemany(
        "INSERT INTO documents (title, content) VALUES (?, ?)",
        sample_documents
    )
    
    conn.commit()
    conn.close()
    
    print(f"Successfully added {len(sample_documents)} sample documents!")

if __name__ == "__main__":
    add_sample_documents()

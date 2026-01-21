from flask import Flask, render_template, request, redirect
from model import search
from database import init_db, get_connection

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    results = []
    query = ""
    error = None
    searched = False
    
    if request.method == "POST":
        searched = True
        try:
            query = request.form.get("query", "").strip()
            print(f"DEBUG: Received POST request with query: '{query}'")  # Debug
            
            if query:
                results = search(query)
                print(f"DEBUG: Search returned {len(results)} results")  # Debug
            else:
                error = "Please enter a search query."
        except Exception as e:
            error = f"An error occurred: {str(e)}"
            print(f"DEBUG: Search error: {e}")
            import traceback
            traceback.print_exc()
    
    return render_template("index.html", results=results, query=query, error=error, searched=searched)

@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        title = request.form["title"]
        content = request.form["content"]

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO documents (title, content) VALUES (?, ?)",
            (title, content)
        )
        conn.commit()
        conn.close()

        return redirect("/admin")

    return render_template("admin.html")

if __name__ == "__main__":
    app.run(debug=True)

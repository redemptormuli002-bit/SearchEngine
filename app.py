from flask import Flask, render_template, request
import json

app = Flask(__name__)

# Load searchable data
with open("data/pages.json", "r") as file:
    pages = json.load(file)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q", "").lower()

    results = []

    for page in pages:
        if query in page["title"].lower() or query in page["content"].lower():
            results.append(page)

    return render_template(
        "results.html",
        query=query,
        results=results
    )

if __name__ == "__main__":
    app.run(debug=True)
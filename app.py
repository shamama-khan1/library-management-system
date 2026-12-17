from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

books = [
    {"id": 1, "title": "Python Programming", "author": "John Smith", "status": "Available"},
    {"id": 2, "title": "Clean Code", "author": "Robert Martin", "status": "Available"},
    {"id": 3, "title": "Database Systems", "author": "Thomas Connolly", "status": "Issued"},
    {"id": 4, "title": "Artificial Intelligence", "author": "Stuart Russell", "status": "Available"},
     {"id": 5, "title": "cloud computing", "author": "Stuart Russell", "status": "Available"}
]

@app.route("/")
def home():
    search = request.args.get("search", "").strip().lower()
    filtered = [
        book for book in books
        if search in book["title"].lower() or search in book["author"].lower()
    ]
    return render_template(
        "index.html",
        books=filtered,
        total=len(books),
        available=sum(b["status"] == "Available" for b in books),
        issued=sum(b["status"] == "Issued" for b in books)
    )

@app.route("/add", methods=["POST"])
def add_book():
    title = request.form.get("title", "").strip()
    author = request.form.get("author", "").strip()
    if title and author:
        books.append({
            "id": max([b["id"] for b in books], default=0) + 1,
            "title": title,
            "author": author,
            "status": "Available"
        })
    return redirect(url_for("home"))

@app.route("/issue/<int:book_id>", methods=["POST"])
def issue_book(book_id):
    for book in books:
        if book["id"] == book_id and book["status"] == "Available":
            book["status"] = "Issued"
            break
    return redirect(url_for("home"))

@app.route("/return/<int:book_id>", methods=["POST"])
def return_book(book_id):
    for book in books:
        if book["id"] == book_id and book["status"] == "Issued":
            book["status"] = "Available"
            break
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=False)

from flask import Flask, render_template

app = Flask(__name__)

products = [
    {"id": 1, "name": "Dune", "author": "Frank Herbert", "price": 85, "category": "Bilim Kurgu", "rating": 4.9},
    {"id": 2, "name": "1984", "author": "George Orwell", "price": 65, "category": "Distopya", "rating": 4.8},
    {"id": 3, "name": "Suc ve Ceza", "author": "Dostoyevski", "price": 75, "category": "Klasik", "rating": 4.7},
    {"id": 4, "name": "Simyaci", "author": "Paulo Coelho", "price": 55, "category": "Roman", "rating": 4.6},
    {"id": 5, "name": "Sapiens", "author": "Yuval Noah Harari", "price": 95, "category": "Tarih", "rating": 4.8},
    {"id": 6, "name": "Kucuk Prens", "author": "Antoine de Saint-Exupery", "price": 45, "category": "Klasik", "rating": 4.9},
]

@app.route("/")
def index():
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

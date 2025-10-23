from flask import Flask, render_template

app = Flask(__name__)

# Mahsulotlar ro‘yxati
products = [
    {"id": 1, "name": "Infinix Smart 8", "price": "1 299 000 so‘m", "image": "https://images.uzum.uz/cut6u6el8kfm9qevr5m0/original.jpg"},
    {"id": 2, "name": "Redmi Note 13", "price": "2 499 000 so‘m", "image": "https://images.uzum.uz/cv7n38el8kfm9qevj5r0/original.jpg"},
    {"id": 3, "name": "Samsung A15", "price": "2 799 000 so‘m", "image": "https://images.uzum.uz/ctn2qf8vgbj4abct2p4g/original.jpg"},
    {"id": 4, "name": "iPhone 13 Pro", "price": "8 499 000 so‘m", "image": "https://images.uzum.uz/ckkfj14ifoubkc6p6g60/original.jpg"},
]

@app.route('/')
def index():
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

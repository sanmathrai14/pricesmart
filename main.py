from flask import Flask, render_template, request, redirect, session
from werkzeug.security import generate_password_hash, check_password_hash
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = "pricesmart_secret"


users = {}
search_history = {}
price_history = {}


def generate_price(base):
    return base + random.randint(-1500, 1500)

def get_prices(product):
    base_price = random.randint(45000, 65000)
    return [
        {"site": "Amazon", "price": generate_price(base_price)},
        {"site": "Flipkart", "price": generate_price(base_price)},
        {"site": "eBay", "price": generate_price(base_price)},
        {"site": "Walmart", "price": generate_price(base_price)}
    ]


def analyze_price_trend(product):
    prices = price_history.get(product, [])

    
    if len(prices) < 2:
        return "📊 Collecting price data..."

    last = prices[-1]
    previous = prices[-2]

    if last < previous:
        return "✅ Price is dropping. Good time to buy!"
    elif last > previous:
        return "⏳ Price is rising. Consider waiting."
    else:
        return "⚖️ Price is stable."


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        email = request.form["email"]
        password = generate_password_hash(request.form["password"])
        mobile = request.form["mobile"]

        users[email] = {
            "password": password,
            "mobile": mobile
        }
        return redirect("/login")
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = users.get(email)
        if user and check_password_hash(user["password"], password):
            session["user"] = email
            search_history.setdefault(email, [])
            return redirect("/dashboard")
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    history = search_history.get(session["user"], [])
    return render_template("dashboard.html", history=history)

@app.route("/search", methods=["POST"])
def search():
    if "user" not in session:
        return redirect("/login")

    product = request.form["product"].lower()
    email = session["user"]

   
    search_history[email].append(product)

    prices = get_prices(product)
    best_price = min(p["price"] for p in prices)

    
    price_history.setdefault(product, []).append(best_price)

    recommendation = analyze_price_trend(product)

    return render_template(
        "search.html",
        product=product,
        prices=prices,
        best=best_price,
        recommendation=recommendation
    )

@app.route("/clear-history")
def clear_history():
    if "user" in session:
        search_history[session["user"]] = []
    return redirect("/dashboard")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask, render_template, request

app = Flask(__name__)

# Menu items and prices
MENU = {
    "Unlimited Premium Angus T-Bone": 730,
    "Unlimited Premium Angus Sirloin": 580,
    "Caesar Salad": 150,
    "Unlimited Steak Rice": 80,
    "Chicken Barbeque": 160,
    "Pork Barbeque": 165,
    "Unlimited Mushroom Soup": 60,
    " Sparkling Water": 25
}

@app.route("/", methods=["GET", "POST"])
def index():
    summary = None
    total = 0

    if request.method == "POST":
        name = request.form.get("name")
        address = request.form.get("address")
        contact = request.form.get("contact")
        
        items = []
        for item in MENU:
            if request.form.get(item):  # checkbox checked
                qty = int(request.form.get(f"{item}_qty", 1))
                price = MENU[item]
                subtotal = qty * price
                total += subtotal

        summary = {
            "name": name,
            "address": address,
            "contact": contact,
            "total": total
        }

    return render_template("index.html", menu=MENU, summary=summary)

if __name__ == "__main__":
    app.run(debug=True)

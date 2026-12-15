from flask import Flask, render_template, request, redirect, url_for, session

import menu
import csv
import os

app = Flask(__name__)

# Flask uses this key to protect session data.
# For learning, this is a development key. Change it before deployment.
app.secret_key = "food_hub_development_key"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")

os.makedirs(DATA_DIR, exist_ok=True)
CUSTOMER_FILE = os.path.join(DATA_DIR, "customer_backup.csv")


def register_or_find_customer(phone_number, customer_name):

    # If the CSV file exists, search for the phone number.
    if os.path.exists(CUSTOMER_FILE):

        with open(CUSTOMER_FILE, mode="r", newline="", encoding="utf-8") as f:

            reader = csv.DictReader(f)

            for row in reader:

                if row.get("PHONE_NUMBER") == phone_number:
                    return row.get("CUSTOMER_NAME"), "Existing customer"

    # If the phone number is not found, a name is required.
    if not customer_name:
        return None, "Please enter your name to register."

    # Check whether the file already exists and has content.
    file_exists = os.path.exists(CUSTOMER_FILE)
    write_header = not file_exists or os.path.getsize(CUSTOMER_FILE) == 0

    with open(CUSTOMER_FILE, mode="a", newline="", encoding="utf-8") as f:

        writer = csv.writer(f)

        if write_header:
            writer.writerow(["PHONE_NUMBER", "CUSTOMER_NAME"])

        writer.writerow([phone_number, customer_name])

    return customer_name, "Registered"


@app.route("/", methods=["GET", "POST"])
def home():

    message = ""

    if request.method == "POST":

        action = request.form.get("action")

        # CUSTOMER STARTS AN ORDER
        if action == "start":

            phone_number = request.form.get("phone_number", "").strip()
            customer_name = request.form.get("customer_name", "").strip()

            if not phone_number:
                message = "Please enter your phone number."

            else:

                name, status = register_or_find_customer(
                    phone_number, customer_name
                )

                if name is None:
                    message = status

                else:
                    session["customer"] = {
                        "phone_number": phone_number,
                        "customer_name": name
                    }

                    session["cart"] = []
                    session.pop("last_order", None)

                    message = f"{name.title()}: {status}"

        # CUSTOMER ADDS AN ITEM
        elif action == "add":

            if "customer" not in session:
                message = "Please start an order first."

            else:

                item_id = request.form.get("item_id", "").strip()
                quantity_input = request.form.get("quantity", "").strip()

                if item_id not in menu.menu:
                    message = "Please choose a valid item ID."

                elif not menu.menu[item_id]["available"]:
                    message = "Sorry, this item is unavailable."

                else:

                    try:
                        quantity = int(quantity_input)

                        if quantity <= 0:
                            raise ValueError

                        item = menu.menu[item_id]

                        cart = session.get("cart", [])

                        price = item["price"] * quantity

                        cart.append({
                            "item_id": item_id,
                            "item": item["item"],
                            "quantity": quantity,
                            "unit_price": item["price"],
                            "total": price
                        })

                        session["cart"] = cart

                        message = f"{quantity} x {item['item'].title()} added to cart."

                    except ValueError:
                        message = "Please enter a valid positive quantity."

        # CUSTOMER CHECKS OUT
        elif action == "checkout":

            cart = session.get("cart", [])

            if not cart:
                message = "Your cart is empty. Please add an item."

            else:

                total_bill = sum(item["total"] for item in cart)

                session["last_order"] = {
                    "customer": session.get("customer"),
                    "cart": cart,
                    "total_bill": total_bill
                }

                session.pop("customer", None)
                session.pop("cart", None)

                return render_template(
                    "index.html",
                    menu_items=menu.menu,
                    order_complete=session["last_order"]
                )

        # CUSTOMER EXITS
        elif action == "exit":

            session.clear()
            message = "Thank you for visiting Food Hub!"

    return render_template(
        "index.html",
        menu_items=menu.menu,
        customer=session.get("customer"),
        cart=session.get("cart", []),
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)

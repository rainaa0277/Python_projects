
from flask import Flask, render_template, request, redirect, url_for, flash

from utility import (
    csv_reader,
    csv_writer,
    delete_contact,
    name_search,
    number_search
)

app = Flask(__name__)

# Development secret (replace before production deployment)
app.secret_key = "contact-book-development-key"


@app.route("/", methods=["GET", "POST"])
def home():

    search_results = None
    search_message = None

    if request.method == "POST":

        action = request.form.get("action")

        # 1. ADD CONTACT
        if action == "add":

            contact_info = {
                "name": request.form.get("name", "").strip(),
                "phone": request.form.get("phone", "").strip(),
                "email": request.form.get("email", "").strip(),
                "city": request.form.get("city", "").strip()
            }

            if not all(contact_info.values()):
                flash("All fields are required.", "error")

            elif (
                not contact_info["phone"].isdigit()
                or len(contact_info["phone"]) != 10
            ):
                flash("Phone number must contain 10 digits.", "error")

            else:
                try:
                    csv_writer(contact_info)
                    flash("Contact added successfully!", "success")

                except ValueError as error:
                    flash(str(error), "error")

        # 2. SEARCH CONTACT
        elif action == "search":

            search_type = request.form.get("search_type")
            query = request.form.get("query", "").strip()

            if not query:
                flash("Please enter a search value.", "error")

            elif search_type == "name":
                search_results = name_search(query)

            elif search_type == "phone":
                search_results = number_search(query)

            else:
                flash("Invalid search option.", "error")

            if search_results is not None:
                if search_results.empty:
                    search_message = "No matching contacts found."

        # 3. DELETE CONTACT
        elif action == "delete":

            name = request.form.get("name", "").strip()
            phone = request.form.get("phone", "").strip()

            deleted = delete_contact(name, phone)

            if deleted:
                flash("Contact deleted successfully!", "success")
            else:
                flash("Contact not found.", "error")

        else:
            flash("Invalid operation.", "error")

        # Prevent duplicate form submissions on refresh
        if action != "search":
            return redirect(url_for("home"))

    # 4. VIEW CONTACTS
    contacts = csv_reader().to_dict(orient="records")

    if search_results is not None:
        search_results = search_results.to_dict(orient="records")

    return render_template(
        "index.html",
        contacts=contacts,
        search_results=search_results,
        search_message=search_message
    )


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )

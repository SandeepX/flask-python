from flask import Blueprint, render_template, request, redirect, flash
from services.contact_service import ContactService

public_bp = Blueprint('public', __name__)


@public_bp.route("/")
def home():
    return render_template("index.html", title="Home")


@public_bp.route("/about")
def about():
    return render_template("about.html", title="About")


@public_bp.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        ContactService.save_message(name, email, message)

        return redirect("/contact")

    return render_template("contact.html")

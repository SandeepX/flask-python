from flask import Flask, render_template, request, redirect
from models.contact import db, Contact
from flask_migrate import Migrate
from sqlalchemy import desc
app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///flask.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)
@app.route("/")
def home():
    return render_template("index.html", title="Home")

@app.route("/about")
def about():
    return render_template("about.html", title="About")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]

        new_contact = Contact(name=name, email=email, message=message)
        db.session.add(new_contact)
        db.session.commit()

        return redirect("/success")

    return render_template("contact.html")


@app.route("/success")
def success():
    return render_template("success.html")


# === ADMIN PAGE ===
@app.route("/contact/messages")
def admin_messages():
    messages = Contact.query.order_by(desc(Contact.id)).all()
   # print(messages)
    return render_template("admin_messages.html", messages=messages)


if __name__ == "__main__":
    app.run(debug=True)

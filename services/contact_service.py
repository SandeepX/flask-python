# services/contact_service.py
from models.contact import Contact
from models import db
from flask import flash


class ContactService:

    @staticmethod
    def save_message(name: str, email: str, message: str):
        new_contact = Contact(name=name, email=email, message=message)
        db.session.add(new_contact)
        db.session.commit()
        flash("Your message has been sent successfully", "success")

    @staticmethod
    def delete_message(message_id: int):
        message = Contact.query.get(message_id)
        if message:
            db.session.delete(message)
            db.session.commit()
            flash("Message deleted Successfully.", "success")
        else:
            flash("Message not found.", "danger")
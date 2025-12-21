# services/contact_service.py
import csv
from io import StringIO
from models.contact import Contact
from models import db
from flask import flash, make_response
from sqlalchemy import desc, String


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

    @staticmethod
    def get_messages(page=1, per_page=5, search_query=None):
        query = Contact.query.order_by(desc(Contact.id))

        if search_query:
            search = f"%{search_query}%"
            query = query.filter(
                (Contact.name.ilike(search)) |
                (Contact.email.ilike(search)) |
                (Contact.message.ilike(search))
            )

        return query.paginate(page=page, per_page=per_page, error_out=False)

    @staticmethod
    def export_messages_to_csv():
        messages = Contact.query.order_by(Contact.id).all()

        si = StringIO()
        writer = csv.writer(si)
        writer.writerow(['ID','Name','Email','Message'])

        for msg in messages:
            writer.writerow(([msg.id, msg.name, msg.email, msg.message]))

        output = make_response(si.getvalue())
        output.headers['Content-Disposition'] = "attachment; filename=contacts.csv"
        output.headers["Content-type"] = "text/csv"
        return output



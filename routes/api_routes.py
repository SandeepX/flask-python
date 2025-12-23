from flask import Blueprint, jsonify, request
from models.contact import Contact
from models import db
from sqlalchemy import desc

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route("/contacts", methods=["GET"])
def get_contacts():
    contacts = Contact.query.order_by(desc(Contact.id)).all()

    data = []

    for c in contacts:
        data.append({
            "id": c.id,
            "name": c.name,
            "email": c.email,
            "message": c.message
        })

    return jsonify({
        "status" : "success",
        "count": len(data),
        "data": data
    },200)

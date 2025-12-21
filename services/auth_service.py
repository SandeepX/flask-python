from models.admin import Admin
from models.contact import Contact
from sqlalchemy import desc
from flask import session, flash

class AuthService:

    @staticmethod
    def login(username: str, password: str):
        """Authenticate admin and set session. Returns True if success, else False."""
        admin = Admin.query.filter_by(username=username).first()
        if admin and admin.check_password(password):
            session['admin_logged_in'] = True
            session['admin_id'] = admin.id
            session['admin_username'] = admin.username
            flash(f"Welcome {admin.username}!", "success")
            return True
        flash("Invalid credentials", "danger")
        return False

    @staticmethod
    def logout():
        """Clear admin session."""
        session.pop('admin_logged_in', None)
        session.pop('admin_id', None)
        session.pop('admin_username', None)
        flash("Logged out successfully.", "info")

    @staticmethod
    def get_messages():
        """Return all messages ordered by latest first."""
        return Contact.query.order_by(desc(Contact.id)).all()

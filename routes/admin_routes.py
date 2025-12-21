# routes/admin_routes.py
from flask import Blueprint, render_template, request, redirect, session, url_for
from services.auth_service import AuthService
from services.contact_service import ContactService

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


@admin_bp.route("/login", methods=['GET', 'POST'])
def admin_login():
    admin = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        admin = AuthService.login(username, password)

    if admin:
        return redirect('/admin/messages')

    return render_template('login.html')


@admin_bp.route("/logout")
def admin_logout():
    AuthService.logout()
    return redirect(url_for("public.home"))


@admin_bp.route("/messages")
def admin_messages():
    if not session.get('admin_logged_in'):
        return redirect('/admin/login')
    messages = AuthService.get_messages()
    return render_template("admin_messages.html", messages=messages)

@admin_bp.route("/messages/delete/<int:message_id>", methods=["POST"])
def delete_message(message_id):
    if not session.get('admin_logged_in'):
        return redirect('/admin/login')

    ContactService.delete_message(message_id)
    return redirect(url_for("admin.admin_messages"))

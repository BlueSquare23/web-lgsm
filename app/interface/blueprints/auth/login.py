from app.interface.use_cases import verify_user_totp
from datetime import timedelta

from werkzeug.security import check_password_hash
from flask_login import (
    login_user,
    confirm_login,
    logout_user,
    current_user,
)
from flask import (
    render_template,
    redirect,
    url_for,
    request,
    flash,
    current_app,
)

from app.interface.forms.auth import LoginForm 
from app.interface.forms.validation_errors import validation_errors
from app.interface.http.client_ip import get_client_ip

from app.interface.use_cases import list_users, is_blocked_blocklist, query_user, add_failed_blocklist, add_failed_blocklist, log_audit_event

from . import auth_bp

from app.interface.auth.auth_user import AuthUser

######### Login Route #########

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    # Create LoginForm.
    form = LoginForm()

    if not list_users():
        flash("Please add a user!", category="success")
        return redirect(url_for("auth.setup"))

    ip = get_client_ip(request)

    if is_blocked_blocklist(ip):
        return 'Access denied', 403

    if request.method == "GET":
        return render_template("login.html", user=current_user, form=form), 200

    # Handle Invalid form submissions.
    if not form.validate_on_submit():
        validation_errors(form)
        return redirect(url_for("auth.login"))

    username = form.username.data
    password = form.password.data
    otp_code = form.otp_code.data

    # Check login info.
    user = query_user('username', username)
    if user == None:
        add_failed_blocklist(ip)
        flash("Incorrect Username or Password!", category="error")
        return render_template("login.html", user=current_user, form=form), 403

    current_app.logger.info(user)

    if not check_password_hash(user.password, password):
        add_failed_blocklist(ip)
        flash("Incorrect Username or Password!", category="error")
        return render_template("login.html", user=current_user, form=form), 403

    if current_user.is_authenticated:
        logout_user()

    two_weeks_delta = timedelta(days=14)

    # Handle 2fa Logins.
    if user.otp_enabled:
        # For case where user is setting up otp for first time.
        if not user.otp_setup:
            auth_user = AuthUser(user.id)
            current_app.logger.info(auth_user.id)

            login_user(auth_user, remember=True, duration=two_weeks_delta)
            confirm_login()
            log_audit_event(user.id,  f"User '{username}' logged in")
            flash("Please setup two factor authentication!", category="success")
            return redirect(url_for("auth.two_factor_setup"))

        if not verify_user_totp(user.id, otp_code):
            add_failed_blocklist(ip)
            flash("Invalid otp 2fa code!", category="error")
            return render_template("login.html", user=current_user, form=form), 403

    flash("Logged in!", category="success")
    auth_user = AuthUser(user.id)
    current_app.logger.info(auth_user)
    login_user(auth_user, remember=True, duration=two_weeks_delta)
    confirm_login()
    log_audit_event(user.id,  f"User '{username}' logged in")
    return redirect(url_for("main.home"))



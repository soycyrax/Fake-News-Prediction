from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user
from werkzeug.security import check_password_hash, generate_password_hash

from . import db
from .models import User

auth = Blueprint("auth", __name__)


@auth.route("/login")
def login():
    return render_template("login.html")


@auth.route("/login", methods=["POST"])
def login_post():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "" or password == "":
        flash("Please enter details.")
        return redirect(url_for("auth.login"))

    user = User.query.filter_by(username=username).first()

    if not user:
        flash("Please check login details and try again.")
        return redirect(url_for("auth.login"))

    if check_password_hash(user.password, password):
        login_user(user)
        return redirect(url_for("main.welcome"))

    flash("Incorrect password.")
    return redirect(url_for("auth.login"))


@auth.route("/signup")
def signup():
    return render_template("signup.html")


@auth.route("/signup", methods=["POST"])
def signup_post():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == "" or password == "":
        flash("Please enter details.")
        return redirect(url_for("auth.signup"))

    user = User.query.filter_by(username=username).first()

    if user:
        flash("Username already exists.")
        return redirect(url_for("auth.signup"))

    new_user = User(username=username, password=generate_password_hash(password, method="pbkdf2:sha256"))

    db.session.add(new_user)
    db.session.commit()

    return redirect(url_for("auth.login"))


@auth.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.home"))

from flask import Blueprint, render_template, redirect, url_for, flash, request
from .models import User
from werkzeug.security import generate_password_hash, check_password_hash
from . import db
from flask_login import login_user, logout_user, login_required

auth = Blueprint('auth', __name__)

@auth.route('/login')
def login():
	return render_template('login.html')


@auth.route('/login', methods=['POST'])
def login_post():
	username = request.form.get('username')
	password = request.form.get('password')

	if username == '' or password == '':
		flash('Please enter details.')
		return redirect(url_for('auth.login'))

	user = User.query.filter_by(username=username).first()

	if not user:
		flash('Please check login details and try again.')
		return redirect(url_for('auth.login'))

	if user:
		if check_password_hash(user.password, password):
			login_user(user)
			return redirect(url_for('main.welcome'))
		else:
			flash('Incorrect password.')
			return redirect(url_for('auth.login'))


	# if user is None and not check_password_hash(user.password, password):
	# 	flash('Please check login details and try again')
	# 	return redirect(url_for('auth.login'))

	# login_user(user)

	# return redirect(url_for('main.welcome'))

@auth.route('/signup') 
def signup():
	return render_template('signup.html')


@auth.route('/signup', methods=['POST'])
def signup_post():
	username = request.form.get('username')
	password = request.form.get('password')

	if username == '' or password == '':
		flash('Please enter details.')
		return redirect(url_for('auth.signup'))

	#if user has already signed up
	user = User.query.filter_by(username=username).first()

	if user:
		flash('Username already exists.')
		return redirect(url_for('auth.signup'))

	new_user = User(username=username, password=generate_password_hash(password, method='pbkdf2:sha256'))

	db.session.add(new_user)
	db.session.commit()

	return redirect(url_for('auth.login'))

@auth.route('/logout')
@login_required
def logout():
	logout_user()
	return redirect(url_for('main.home'))

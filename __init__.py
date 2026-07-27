from flask import Flask, render_template, redirect, url_for, request
import pickle
import os
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

db = SQLAlchemy()

def create_app():
	app = Flask(__name__)
	db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'db.sqlite3')

	app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
	app.config['SECRET_KEY'] = 'thisismasecretkey'
	app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path.replace(os.sep, '/')

	db.init_app(app)

	login_manager = LoginManager()
	#when user is not authenticated he will be redirected to login page
	login_manager.login_view = 'auth.login'
	login_manager.init_app(app)

	from .models import User
	with app.app_context():
		db.create_all()

	#when user is logged in flask_login will create a cookie with user details
	#when user sends requests it also sends cookie with it
	#user loader will use the userid and check in db
	#user_loader is the decorator
	@login_manager.user_loader
	def load_user(user_id):
		#here user_id is from cookie
		return User.query.get(int(user_id))

	#login signup and logout
	from .auth import auth as auth_blueprint
	app.register_blueprint(auth_blueprint)

	#index and profile
	from .main import main as main_blueprint
	app.register_blueprint(main_blueprint)

	return app

app = create_app()


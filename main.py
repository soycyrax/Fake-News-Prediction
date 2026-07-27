from flask import Blueprint, render_template, request, flash, redirect, url_for
from . import db
from flask_login import login_required
#from .predictor import predictValue as predictvalue
import pickle
import sys

main = Blueprint('main', __name__)
model = None

@main.route('/')
def home():
	return render_template('home.html')

# @main.app_errorhandler(404)
# def not_found(error):
# 	return render_template('404.html'), 404

@main.route('/<path:path>')
def page_not_found(path):
    return render_template('404.html'), 404

@main.route('/welcome', methods=['GET', 'POST'])
@login_required
def welcome(statement = None):
	return render_template('welcome.html')


@main.route('/result', methods=['GET', 'POST'])
@login_required
def result(statement = None):
	stmt = request.form['statement']
	if stmt:
		result, proba = predictValue(stmt)
		return render_template('result.html', statement = request.form['statement'], final = result, probability = proba)
	flash('Please enter headline')
	return redirect(url_for('main.welcome'))


def predictValue(query):
	global model
	if query != None:
		import os.path
		BASE_DIR = os.path.dirname(os.path.abspath(__file__))
		classi = os.path.join(BASE_DIR, 'final_model.sav')
		if model is None:
			import sklearn.linear_model._logistic as logistic
			sys.modules['sklearn.linear_model.logistic'] = logistic
			with open(classi, 'rb') as model_file:
				model = pickle.load(model_file)
		prediction = model.predict([query])
		proba = model.predict_proba([query])
		return prediction[0], proba[0][1]

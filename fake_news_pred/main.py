import pickle
import sys
import warnings

from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required
from sklearn.exceptions import InconsistentVersionWarning

from . import BASE_DIR

main = Blueprint("main", __name__)
model = None


@main.route("/")
def home():
    return render_template("home.html")


@main.route("/<path:path>")
def page_not_found(path):
    return render_template("404.html"), 404


@main.route("/welcome", methods=["GET", "POST"])
@login_required
def welcome(statement=None):
    return render_template("welcome.html")


@main.route("/result", methods=["GET", "POST"])
@login_required
def result(statement=None):
    stmt = request.form["statement"]
    if stmt:
        prediction, proba = predictValue(stmt)
        return render_template(
            "result.html",
            statement=request.form["statement"],
            final=prediction,
            probability=proba,
        )
    flash("Please enter headline")
    return redirect(url_for("main.welcome"))


def predictValue(query):
    global model
    if query is not None:
        classi = BASE_DIR / "final_model.sav"
        if model is None:
            import sklearn.linear_model._logistic as logistic

            sys.modules["sklearn.linear_model.logistic"] = logistic
            with warnings.catch_warnings():
                warnings.filterwarnings("ignore", category=InconsistentVersionWarning)
                with open(classi, "rb") as model_file:
                    model = pickle.load(model_file)
            make_legacy_model_compatible(model)
        prediction = model.predict([query])
        proba = model.predict_proba([query])
        return prediction[0], proba[0][1]


def make_legacy_model_compatible(pipeline):
    vectorizer = pipeline.named_steps.get("LogR_tfidf")
    if vectorizer is None:
        return

    transformer = getattr(vectorizer, "_tfidf", None)
    if transformer is None:
        return

    for attr in ("norm", "use_idf", "smooth_idf", "sublinear_tf"):
        if not hasattr(vectorizer, attr) and hasattr(transformer, attr):
            setattr(vectorizer, attr, getattr(transformer, attr))

    if not hasattr(transformer, "idf_") and hasattr(transformer, "_idf_diag"):
        transformer.idf_ = transformer._idf_diag.diagonal()

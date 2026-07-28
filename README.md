# Fake News Prediction

A Flask web app that predicts whether a news headline is likely to be fake or real. The app includes user signup/login, a simple headline submission flow, and a saved scikit-learn model pipeline for prediction.

## Features

- User authentication with Flask-Login
- SQLite-backed user storage with Flask-SQLAlchemy
- Fake/real headline prediction from a saved ML model
- Prediction confidence score shown on the result page
- Bootstrap-based HTML templates

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Login
- scikit-learn
- SQLite
- Gunicorn

## Project Structure

```text
fake_news_pred/
|-- auth.py              # Login, signup, and logout routes
|-- main.py              # Main app routes and prediction logic
|-- models.py            # SQLAlchemy user model
|-- __init__.py          # Flask app factory and setup
|-- final_model.sav      # Saved scikit-learn prediction model
|-- requirements.txt     # Python dependencies
|-- Procfile             # Deployment process command
|-- static/              # CSS assets
`-- templates/           # HTML templates
```

## Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd fake_news_pred
```

### 2. Create and activate a virtual environment

Use one of the options below depending on the Python version installed on your system.

#### Option A: Python 3.11

```bash
py -3.11 -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

#### Option B: Python 3.14

Python 3.14 needs newer compiled wheels for packages such as scikit-learn, numpy, and scipy. Use these commands instead of installing the pinned scikit-learn version from `requirements.txt`:

```bash
py -3.14 -m venv venv
venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install requests gunicorn flask flask_sqlalchemy flask_login
python -m pip install "scikit-learn>=1.9"
```

On macOS or Linux, replace `venv\Scripts\activate` with:

```bash
source venv/bin/activate
```

### 3. Run the app

From the project directory, set the Flask app and start the server:

```bash
set FLASK_APP=fake_news_pred
python -m flask run
```

Use `fake_news_pred` for the current GitHub version of this project. If you are running an older local copy where the app package folder is named `Fake_News_Prediction`, set `FLASK_APP=Fake_News_Prediction` instead.

On macOS or Linux:

```bash
export FLASK_APP=fake_news_pred
python -m flask run
```

Then open:

```text
http://127.0.0.1:5000
```

## Usage

1. Create an account from the Sign Up page.
2. Log in with your username and password.
3. Enter a news headline.
4. Submit the form to see the prediction and probability score.

## Model Note

The included `final_model.sav` file is a serialized scikit-learn model pipeline. It was created with an older scikit-learn version, so the application includes a compatibility alias when loading the model with newer scikit-learn releases.

For long-term maintenance, retrain and resave the model with the current project dependency versions.

## Deployment

The project includes a `Procfile` for Gunicorn-based hosting platforms:

```text
web: gunicorn -w 4 -b "0.0.0.0:$PORT" fake_news_pred:app
```

Make sure the platform installs dependencies from `requirements.txt` and has access to `final_model.sav`.

## License

Add a license before publishing if you want to define how others may use or modify this project.

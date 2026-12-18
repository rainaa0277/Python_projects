
import os
import json
import secrets
import time

import requests
from flask import Flask, redirect, request, session
from dotenv import load_dotenv

# Load credentials from .env
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

CLIENT_ID = os.getenv("WHOOP_CLIENT_ID")
CLIENT_SECRET = os.getenv("WHOOP_CLIENT_SECRET")
REDIRECT_URI = os.getenv("WHOOP_REDIRECT_URI")

AUTH_URL = "https://api.prod.whoop.com/oauth/oauth2/auth"
TOKEN_URL = "https://api.prod.whoop.com/oauth/oauth2/token"

SCOPES = [
    "read:recovery",
    "read:cycles",
    "read:sleep",
    "read:workout",
    "read:profile",
    "read:body_measurement",
    "offline"
]

TOKEN_FILE = "whoop_tokens.json"


@app.route("/")
def home():
    return """
    <h2>My WHOOP Python App</h2>
    <a href="/login">Connect WHOOP Account</a>
    """


@app.route("/login")
def login():

    # Generate a random state for security
    state = secrets.token_urlsafe(16)
    session["oauth_state"] = state

    params = {
        "response_type": "code",
        "client_id": CLIENT_ID,
        "redirect_uri": REDIRECT_URI,
        "scope": " ".join(SCOPES),
        "state": state
    }

    return redirect(
        requests.Request("GET", AUTH_URL, params=params).prepare().url
    )


@app.route("/callback")
def callback():

    # Check whether WHOOP returned an error
    error = request.args.get("error")

    if error:
        return f"WHOOP authorization failed: {error}", 400

    # Get authorization code
    authorization_code = request.args.get("code")

    # Validate OAuth state
    returned_state = request.args.get("state")
    saved_state = session.pop("oauth_state", None)

    if not saved_state or returned_state != saved_state:
        return "Invalid OAuth state. Please try again.", 400

    if not authorization_code:
        return "Authorization code not received.", 400

    # Exchange authorization code for tokens
    token_data = {
        "grant_type": "authorization_code",
        "code": authorization_code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET
    }

    response = requests.post(
        TOKEN_URL,
        data=token_data,
        timeout=30
    )

    if not response.ok:
        return f"Token exchange failed: {response.status_code}", 400

    tokens = response.json()

    # Calculate token expiry time
    tokens["expires_at"] = int(time.time()) + tokens["expires_in"]

    # Save tokens locally
    with open(TOKEN_FILE, "w") as file:
        json.dump(tokens, file, indent=4)

    return """
    <h2>WHOOP connected successfully!</h2>
    <p>Your tokens have been saved in whoop_tokens.json.</p>
    """


if __name__ == "__main__":

    if not all([CLIENT_ID, CLIENT_SECRET, REDIRECT_URI, app.secret_key]):
        raise ValueError("Missing required configuration in .env")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )

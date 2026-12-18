
import os
import json
import time
import requests

from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("WHOOP_CLIENT_ID")
CLIENT_SECRET = os.getenv("WHOOP_CLIENT_SECRET")

TOKEN_FILE = "whoop_tokens.json"
OUTPUT_DIR = "data"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "recovery.json")

TOKEN_URL = "https://api.prod.whoop.com/oauth/oauth2/token"
RECOVERY_URL = "https://api.prod.whoop.com/developer/v2/recovery"


def load_tokens():
    with open(TOKEN_FILE, "r") as file:
        return json.load(file)


def save_tokens(tokens):
    with open(TOKEN_FILE, "w") as file:
        json.dump(tokens, file, indent=4)


def refresh_access_token(tokens):

    refresh_token = tokens.get("refresh_token")

    if not refresh_token:
        raise ValueError(
            "No refresh token found. Reconnect your WHOOP account."
        )

    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "refresh_token",
            "refresh_token": refresh_token,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET
        },
        timeout=30
    )

    response.raise_for_status()

    new_tokens = response.json()

    # Keep the existing refresh token if WHOOP doesn't return a new one.
    if "refresh_token" not in new_tokens:
        new_tokens["refresh_token"] = refresh_token

    new_tokens["expires_at"] = (
        int(time.time()) + new_tokens["expires_in"]
    )

    save_tokens(new_tokens)

    return new_tokens


def get_valid_access_token():

    tokens = load_tokens()

    expires_at = tokens.get("expires_at", 0)

    # Refresh if the token is expired or will expire within 60 seconds.
    if time.time() >= expires_at - 60:
        print("Access token expired or expiring. Refreshing...")
        tokens = refresh_access_token(tokens)

    return tokens["access_token"]


def fetch_recovery_data(access_token):

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    all_records = []
    next_token = None

    while True:

        params = {"limit": 25}

        if next_token:
            params["nextToken"] = next_token

        response = requests.get(
            RECOVERY_URL,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        records = result.get("records", [])
        all_records.extend(records)

        print(f"Retrieved {len(records)} records. "
              f"Total: {len(all_records)}")

        next_token = result.get("next_token")

        if not next_token:
            break

    return all_records


def main():

    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError("WHOOP credentials missing from .env")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    access_token = get_valid_access_token()

    print("Fetching WHOOP recovery data...")

    records = fetch_recovery_data(access_token)

    with open(OUTPUT_FILE, "w") as file:
        json.dump(records, file, indent=4)

    print(f"\nSuccessfully retrieved {len(records)} recovery records.")
    print(f"Saved data to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()

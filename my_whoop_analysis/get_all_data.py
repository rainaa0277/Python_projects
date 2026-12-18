
import os
import json
import time
import requests

from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("WHOOP_CLIENT_ID")
CLIENT_SECRET = os.getenv("WHOOP_CLIENT_SECRET")

BASE_URL = "https://api.prod.whoop.com/developer/v2"
TOKEN_URL = "https://api.prod.whoop.com/oauth/oauth2/token"

TOKEN_FILE = "whoop_tokens.json"
OUTPUT_DIR = "data"


def load_tokens():
    with open(TOKEN_FILE, "r") as file:
        return json.load(file)


def save_tokens(tokens):
    with open(TOKEN_FILE, "w") as file:
        json.dump(tokens, file, indent=4)


def get_access_token():

    tokens = load_tokens()

    if time.time() >= tokens.get("expires_at", 0) - 60:

        refresh_token = tokens.get("refresh_token")

        if not refresh_token:
            raise ValueError("Refresh token missing. Reauthorize WHOOP.")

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

        if "refresh_token" not in new_tokens:
            new_tokens["refresh_token"] = refresh_token

        new_tokens["expires_at"] = (
            int(time.time()) + new_tokens["expires_in"]
        )

        save_tokens(new_tokens)

        tokens = new_tokens

    return tokens["access_token"]


def save_json(filename, data):

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    filepath = os.path.join(OUTPUT_DIR, filename)

    with open(filepath, "w") as file:
        json.dump(data, file, indent=4)

    print(f"Saved: {filepath}")


def fetch_collection(endpoint, headers):

    url = f"{BASE_URL}/{endpoint}"

    all_records = []
    next_token = None

    while True:

        params = {"limit": 25}

        if next_token:
            params["nextToken"] = next_token

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        records = result.get("records", [])
        all_records.extend(records)

        print(
            f"{endpoint}: retrieved {len(records)} records. "
            f"Total: {len(all_records)}"
        )

        next_token = result.get("next_token")

        if not next_token:
            break

    return all_records


def fetch_single(endpoint, headers):

    url = f"{BASE_URL}/{endpoint}"

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def main():

    if not CLIENT_ID or not CLIENT_SECRET:
        raise ValueError("WHOOP credentials missing from .env")

    access_token = get_access_token()

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Accept": "application/json"
    }

    # Collection endpoints
    collections = {
        "recovery": "recovery",
        "cycles": "cycle",
        "sleep": "activity/sleep",
        "workouts": "activity/workout"
    }

    for filename, endpoint in collections.items():

        print(f"\nFetching {filename}...")

        records = fetch_collection(endpoint, headers)

        save_json(f"{filename}.json", records)

    # Individual endpoints
    individual_endpoints = {
        "profile.json": "user/profile/basic",
        "body_measurements.json": "user/measurement/body"
    }

    for filename, endpoint in individual_endpoints.items():

        print(f"\nFetching {filename}...")

        data = fetch_single(endpoint, headers)

        save_json(filename, data)

    print("\nAll WHOOP datasets retrieved successfully!")


if __name__ == "__main__":
    main()

import os
from dotenv import load_dotenv
import requests
from requests.exceptions import HTTPError

load_dotenv()
access_token = os.getenv("NOTION_TOKEN")
BASE_URL = "https://api.notion.com/v1"


def get_headers():
    return {
        "Authorization": f"Bearer {access_token}",
        "Notion-Version": "2022-06-28",
        "Content-Type": "application/json"
    }


# HTTP methods

def post(endpoint, data):
    try:
        url = BASE_URL + endpoint
        response = requests.post(
            url, headers=get_headers(), json=data, timeout=10)
        response.raise_for_status()
        return response.json()

    except HTTPError as e:
        if e.response is not None:
            print(
                f"Error {e.response.status_code}: {e.response.json().get('message')}")
    except requests.exceptions.ConnectionError:
        print("Network error: could not reach Notion. Check your internet connection.")


def patch(endpoint, data):
    try:
        url = BASE_URL + endpoint
        response = requests.patch(
            url, headers=get_headers(), json=data, timeout=10)
        response.raise_for_status()
        return response.json()

    except HTTPError as e:
        if e.response is not None:
            print(
                f"Error {e.response.status_code}: {e.response.json().get('message')}")
    except requests.exceptions.ConnectionError:
        print("Network error: could not reach Notion. Check your internet connection.")


def delete(endpoint):
    try:
        url = BASE_URL + endpoint
        response = requests.delete(url, headers=get_headers(), timeout=10)
        response.raise_for_status()
        return response.json()

    except HTTPError as e:
        if e.response is not None:
            print(
                f"Error {e.response.status_code}: {e.response.json().get('message')}")
    except requests.exceptions.ConnectionError:
        print("Network error: could not reach Notion. Check your internet connection.")

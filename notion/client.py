import os
from dotenv import load_dotenv
import requests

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
    url = BASE_URL + endpoint
    response = requests.post(url, headers=get_headers(), json=data)
    return response.json()


def patch(endpoint, data):
    url = BASE_URL + endpoint
    response = requests.patch(url, headers=get_headers(), json=data)
    return response.json()


def delete(endpoint):
    url = BASE_URL + endpoint
    response = requests.delete(url, headers=get_headers())
    return response.json()

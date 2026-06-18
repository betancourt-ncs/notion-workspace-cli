import os
from notion import client
from dotenv import load_dotenv


load_dotenv()
database_id = os.getenv("NOTION_DATABASE_ID")

# CRUD tasks


def list_tasks():
    raw_response = client.post(f"/databases/{database_id}/query", {})
    results_field = raw_response["results"]
    result = []

    for page in results_field:
        if page["properties"]["Name"]["title"] == []:
            continue
        else:
            task_name = page["properties"]["Name"]["title"][0]["plain_text"]
            result.append(task_name)

    return result


def add_task(task_name):
    payload = {
        "parent": {"database_id": database_id},
        "properties": {
            "Name": {
                "title": [
                    {
                        "text": {
                            "content": task_name
                        }
                    }
                ]
            }
        }
    }

    return client.post("/pages", payload)

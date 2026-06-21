import os
from dotenv import load_dotenv
from notion import client

load_dotenv()
database_id = os.getenv("NOTION_DATABASE_ID")


# CRUD tasks

def list_tasks():
    raw_response = client.post(f"/databases/{database_id}/query", {})
    if raw_response is None:
        return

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


def update_task(task_name, status):
    raw_response = client.post(f"/databases/{database_id}/query", {})
    if raw_response is None:
        return

    results_field = raw_response["results"]
    status_options = ["Not started", "In progress", "Done"]

    if status not in status_options:
        print("Invalid status. "
              "Please try listing task as 'Not started', 'In progress', or 'Done'")
        return

    for page in results_field:
        if page["properties"]["Name"]["title"] == []:
            continue
        page_name = page["properties"]["Name"]["title"][0]["plain_text"]
        if page_name == task_name:
            page_id = page["id"]
            payload = {
                "properties": {
                    "Status": {
                        "status": {
                            "name": status
                        }
                    }
                }
            }
            result = client.patch(f"/pages/{page_id}", payload)
            break
    else:
        print("Task not found")
        return
    return result


def delete_task(task_name):
    raw_response = client.post(f"/databases/{database_id}/query", {})
    if raw_response is None:
        return

    results_field = raw_response["results"]

    for page in results_field:
        if page["properties"]["Name"]["title"] == []:
            continue
        page_name = page["properties"]["Name"]["title"][0]["plain_text"]
        if page_name == task_name:
            page_id = page["id"]
            result = client.delete(f"/blocks/{page_id}")
            break
    else:
        print("Task not found")
        return
    return result

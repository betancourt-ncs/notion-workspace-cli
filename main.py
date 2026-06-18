from notion.tasks import list_tasks, add_task
import json

# result = list_tasks()
# print(json.dumps(result, indent=2))

add_task("Buy milk")
print(list_tasks())

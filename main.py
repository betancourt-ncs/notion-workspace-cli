import sys
from notion import tasks


# CLI interface setup

def main():

    if len(sys.argv) < 2:
        print("Not enough arguments. Usage example: notion add 'Review marketing brief'")
        sys.exit()

    user_command = sys.argv[1].strip().lower()

    # Listing tasks
    if user_command == "list":
        task_list = tasks.list_tasks()

        if task_list:
            for task in task_list:
                print(f"- {task}")
        else:
            print("No tasks found.")

    # Adding a task
    elif user_command == "add":
        if len(sys.argv) < 3:
            print("Please provide a task name. Usage: notion add 'Task name'")
            sys.exit()

        tasks.add_task(sys.argv[2].strip())
        print("Task added.")

    # Updating a task
    elif user_command == "update":
        if len(sys.argv) < 4:
            print(
                "Please provide a task name and status. "
                "Usage: notion update 'Task name' 'task status'")
            sys.exit()

        result = tasks.update_task(sys.argv[2].strip(),
                                   sys.argv[3].strip().capitalize())
        if result:
            print("Task updated.")

    # Deleting a task
    elif user_command == "delete":
        if len(sys.argv) < 3:
            print("Please provide a task name. Usage: notion delete 'Task name'")
            sys.exit()

        result = tasks.delete_task(sys.argv[2].strip())
        if result:
            print("Task deleted.")

    else:
        print("Unknown command. Available commands: list, add, update, delete")


if __name__ == "__main__":
    main()

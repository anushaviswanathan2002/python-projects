# Python To-Do (CLI)

A basic command-line to-do app in Python, no external dependencies. Data is stored in `todos.json` next to the script.

## File
- `todo.py` — CLI app

## Usage
Run commands with Python 3:

- Add a task:
  python3 /home/user/python-projects/todo.py add "Buy milk"

- List tasks (all | pending | done):
  python3 /home/user/python-projects/todo.py list
  python3 /home/user/python-projects/todo.py list --show pending
  python3 /home/user/python-projects/todo.py list --show done

- Mark task done by id:
  python3 /home/user/python-projects/todo.py done 1

- Delete task by id:
  python3 /home/user/python-projects/todo.py delete 1

- Clear all tasks (asks for confirmation; use --yes to skip):
  python3 /home/user/python-projects/todo.py clear
  python3 /home/user/python-projects/todo.py clear --yes

- Help:
  python3 /home/user/python-projects/todo.py -h

## Notes
- Tasks are assigned incremental integer IDs.
- If the JSON file becomes invalid, a backup `.bak` is created and a fresh list is started.

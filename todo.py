#!/usr/bin/env python3
"""
Basic command-line To-Do app in Python.

Features:
- add: add a new task
- list: list tasks (all, pending, or done)
- done: mark a task as completed by id
- delete: delete a task by id
- clear: delete all tasks (with confirmation prompt)

Data is stored in a JSON file next to this script (todos.json).
No external dependencies.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from typing import Any, Dict, List, Optional

APP_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(APP_DIR, "todos.json")
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"


def _now_str() -> str:
    return datetime.now().strftime(DATE_FORMAT)


def load_tasks() -> List[Dict[str, Any]]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                # Corrupt or unexpected format; back it up and start fresh
                backup = DATA_FILE + ".bak"
                try:
                    os.replace(DATA_FILE, backup)
                    print(
                        f"Warning: tasks file was not a list; backed up to {backup} and starting fresh.",
                        file=sys.stderr,
                    )
                except OSError:
                    print(
                        "Warning: tasks file invalid and could not back up; starting fresh.",
                        file=sys.stderr,
                    )
                return []
            return data
    except json.JSONDecodeError:
        backup = DATA_FILE + ".bak"
        try:
            os.replace(DATA_FILE, backup)
            print(
                f"Warning: tasks file was invalid JSON; backed up to {backup} and starting fresh.",
                file=sys.stderr,
            )
        except OSError:
            print(
                "Warning: tasks file invalid and could not back up; starting fresh.",
                file=sys.stderr,
            )
        return []


def save_tasks(tasks: List[Dict[str, Any]]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def next_id(tasks: List[Dict[str, Any]]) -> int:
    return (max((t.get("id", 0) for t in tasks), default=0) or 0) + 1


def add_task(title: str) -> Dict[str, Any]:
    tasks = load_tasks()
    task = {
        "id": next_id(tasks),
        "title": title.strip(),
        "completed": False,
        "created_at": _now_str(),
        "completed_at": None,
    }
    tasks.append(task)
    save_tasks(tasks)
    return task


def find_task(tasks: List[Dict[str, Any]], task_id: int) -> Optional[Dict[str, Any]]:
    for t in tasks:
        if t.get("id") == task_id:
            return t
    return None


def mark_done(task_id: int) -> Dict[str, Any]:
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if not task:
        raise SystemExit(f"Task with id {task_id} not found.")
    if task.get("completed"):
        print("Task is already completed.")
        return task
    task["completed"] = True
    task["completed_at"] = _now_str()
    save_tasks(tasks)
    return task


def delete_task(task_id: int) -> Dict[str, Any]:
    tasks = load_tasks()
    task = find_task(tasks, task_id)
    if not task:
        raise SystemExit(f"Task with id {task_id} not found.")
    tasks = [t for t in tasks if t.get("id") != task_id]
    save_tasks(tasks)
    return task


def clear_tasks(force: bool = False) -> None:
    tasks = load_tasks()
    if not tasks:
        print("No tasks to clear.")
        return
    if not force:
        reply = input("This will delete ALL tasks. Type 'yes' to confirm: ").strip().lower()
        if reply != "yes":
            print("Aborted.")
            return
    save_tasks([])
    print("All tasks cleared.")


def list_tasks(show: str = "all") -> List[Dict[str, Any]]:
    tasks = load_tasks()
    if show == "pending":
        tasks = [t for t in tasks if not t.get("completed")]
    elif show == "done":
        tasks = [t for t in tasks if t.get("completed")]
    # else all
    print_tasks(tasks)
    return tasks


def print_tasks(tasks: List[Dict[str, Any]]) -> None:
    if not tasks:
        print("No tasks.")
        return
    # Determine column widths
    id_w = max(2, max(len(str(t.get("id"))) for t in tasks))
    status_w = 6
    title_w = max(5, min(60, max(len(t.get("title", "")) for t in tasks)))
    created_w = len("created_at")
    # Header
    print(f"{'id':>{id_w}}  {'status':<{status_w}}  {'title':<{title_w}}  {'created_at':<{created_w}}")
    print("-" * (id_w + status_w + title_w + created_w + 8))
    for t in tasks:
        tid = str(t.get("id"))
        status = "done" if t.get("completed") else "todo"
        title = t.get("title", "")
        created = t.get("created_at", "")
        print(f"{tid:>{id_w}}  {status:<{status_w}}  {title:<{title_w}}  {created:<{created_w}}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Basic CLI To-Do app")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="Add a new task")
    a.add_argument("title", help="Task title")

    l = sub.add_parser("list", help="List tasks")
    l.add_argument(
        "--show",
        choices=["all", "pending", "done"],
        default="all",
        help="Which tasks to show (default: all)",
    )

    d = sub.add_parser("done", help="Mark a task as completed by id")
    d.add_argument("id", type=int, help="Task id")

    rm = sub.add_parser("delete", help="Delete a task by id")
    rm.add_argument("id", type=int, help="Task id")

    c = sub.add_parser("clear", help="Delete ALL tasks (asks for confirmation)")
    c.add_argument("--yes", action="store_true", help="Do not prompt for confirmation")

    return p


def main(argv: Optional[List[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.cmd == "add":
        task = add_task(args.title)
        print(f"Added task {task['id']}: {task['title']}")
        return 0
    if args.cmd == "list":
        list_tasks(args.show)
        return 0
    if args.cmd == "done":
        task = mark_done(args.id)
        print(f"Marked task {task['id']} as done.")
        return 0
    if args.cmd == "delete":
        task = delete_task(args.id)
        print(f"Deleted task {task['id']}.")
        return 0
    if args.cmd == "clear":
        clear_tasks(force=args.yes)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\nInterrupted.")
        raise SystemExit(130)

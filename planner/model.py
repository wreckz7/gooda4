from datetime import date
import re

def title(value):
    if not isinstance(value, str) or not value.strip(): raise ValueError("Task title must not be empty.")
    if len(value.strip()) > 120: raise ValueError("Task title is limited to 120 characters.")
    return value.strip()

def due(value):
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", value): raise ValueError("Use YYYY-MM-DD for the due date.")
    try: date.fromisoformat(value)
    except ValueError: raise ValueError("Due date must be a real calendar date.") from None
    return value

def validate(data):
    if not isinstance(data, dict) or type(data.get("next_id")) is not int or data["next_id"] < 1 or not isinstance(data.get("tasks"), list): raise ValueError("Invalid planner data.")
    ids = set()
    for task in data["tasks"]:
        if not isinstance(task, dict) or type(task.get("id")) is not int or task["id"] < 1 or task["id"] in ids: raise ValueError("Invalid or duplicate task ID.")
        if task["id"] >= data["next_id"]: raise ValueError("next_id must be above all saved IDs.")
        ids.add(task["id"]); title(task.get("title")); due(task.get("due"))
        if type(task.get("completed")) is not bool: raise ValueError("Task completion must be true or false.")
    return data

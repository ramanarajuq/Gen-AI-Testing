bugs = [
    {"id": "BUG101", "priority": "High"},
    {"id": "BUG102", "priority": "Low"},
    {"id": "BUG103", "priority": "High"},
    {"id": "BUG104", "priority": "Medium"}
]

high_priority = [bug["id"] for bug in bugs if bug["priority"] == "High"]

print("High Priority Bug IDs:", high_priority)
#program1:
class Bug:
    def __init__(self, bug_id, summary, severity):
        self.bug_id = bug_id
        self.summary = summary
        self.severity = severity

bug = Bug(110, "Login button not working", "High")
print(bug.bug_id)
print(bug.summary)

# Program2:
from dataclasses import dataclass

@dataclass
class Bug:
    bug_id: int
    summary: str
    severity: str

bug = Bug(110, "Login button not working", "High")

print(bug.bug_id)
print(bug.summary)
print(bug.severity)
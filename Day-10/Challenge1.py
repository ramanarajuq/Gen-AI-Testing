# Challenge 1: Bug Management System:

# Create Bug class
class Bug:
    def __init__(self, bug_id, summary, severity):
        self.bug_id = bug_id
        self.summary = summary
        self.severity = severity
        self.status = "Open"

    def display(self):
        print(self.bug_id, "|", self.summary, "|", self.severity, "|", self.status)

    def close(self):
        self.status = "Closed"


# Create bug objects
b1 = Bug("BUG101", "Login button not working", "High")
b2 = Bug("BUG102", "Incorrect page title", "Low")
b3 = Bug("BUG103", "Payment failure", "Critical")

# Store objects in list
bugs = [b1, b2, b3]

# Display all bugs
for bug in bugs:
    bug.display()

# Close second bug
print("\nAfter closing BUG102:\n")
b2.close()
b2.display()
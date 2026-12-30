
""" 
class Bug:
    # Constructor
    def __init__(self, bug_id, summary, severity):
        self.bug_id = bug_id
        self.summary = summary
        self.severity = severity
        self.status = "Open"

    # Display bug details
    def display(self):
        print(self.bug_id, "|", self.summary, "|", self.severity, "|", self.status)

    # Close the bug
    def close(self):
        self.status = "Closed"


# Create three bug objects
bug1 = Bug("BUG101", "Login button not working", "High")
bug2 = Bug("BUG102", "Incorrect page title", "Low")
bug3 = Bug("BUG103", "Payment failure", "Critical")

# Store objects in a list
bugs = [bug1, bug2, bug3]

# Display all bugs
print("All Bug Details:")
for bug in bugs:
    bug.display()

# Close the second bug
bug2.close()

# Display updated status
print("\nAfter Closing BUG102:")
bug2.display()

"""

# Bug management system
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


bug1 = Bug("BUG101", "Login button not working", "High")
bug2 = Bug("BUG102", "Incorrect page title", "Low")
bug3 = Bug("BUG103", "Payment failure", "Critical")

bugs = [bug1, bug2, bug3]

for bug in bugs:
    bug.display()

print("\nAfter closing BUG102:\n")

bug2.close()
bug2.display()
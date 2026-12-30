
class TestCase:

    # Constructor
    def __init__(self, test_id, test_name, expected_result, actual_result):
        self.test_id = test_id
        self.test_name = test_name
        self.expected_result = expected_result
        self.actual_result = actual_result

    # Execute test case
    def run(self):
        if self.expected_result == self.actual_result:
            return "PASS"
        else:
            return "FAIL"

    # Generate report
    def report(self):
        return self.test_id + " | " + self.test_name + " | " + self.run()


# Create five test case objects
tc1 = TestCase("TC01", "Valid registration", "Success", "Success")
tc2 = TestCase("TC02", "Invalid email", "Error", "Error")
tc3 = TestCase("TC03", "Empty username", "Error", "Success")
tc4 = TestCase("TC04", "Duplicate email", "Error", "Error")
tc5 = TestCase("TC05", "Valid password", "Success", "Success")

# Store objects in a list
test_cases = [tc1, tc2, tc3, tc4, tc5]

# Initialize counters
pass_count = 0
fail_count = 0

# Execute all test cases
for test in test_cases:

    result = test.run()
    print(test.report())

    if result == "PASS":
        pass_count += 1
    else:
        fail_count += 1

# Display summary
print("\nTotal:", len(test_cases))
print("PASS:", pass_count)
print("FAIL:", fail_count)

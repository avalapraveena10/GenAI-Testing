
class ChatTest:

    # Constructor
    def __init__(self, test_id, question, expected_keyword, actual_answer):
        self.test_id = test_id
        self.question = question
        self.expected_keyword = expected_keyword
        self.actual_answer = actual_answer

    # Execute chatbot test
    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"

    # Generate report
    def report(self):
        return self.test_id + " | " + self.run()


# Create five ChatTest objects
tc1 = ChatTest("GT01", "What is Python?", "programming",
               "Python is a programming language")

tc2 = ChatTest("GT02", "What is RAG?", "retrieval",
               "RAG uses document search")

tc3 = ChatTest("GT03", "What is Java?", "object-oriented",
               "Java is an object-oriented language")

tc4 = ChatTest("GT04", "What is AI?", "intelligence",
               "AI simulates human intelligence")

tc5 = ChatTest("GT05", "What is SQL?", "database",
               "SQL is used for database operations")


# Store objects in a list
chat_tests = [tc1, tc2, tc3, tc4, tc5]


# Initialize counters
pass_count = 0
fail_count = 0


# Execute all tests
for test in chat_tests:

    result = test.run()
    print(test.report())

    if result == "PASS":
        pass_count += 1
    else:
        fail_count += 1


# Display summary
print("\nTotal:", len(chat_tests))
print("PASS:", pass_count)
print("FAIL:", fail_count)

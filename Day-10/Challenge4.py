# Challenge 4: GenAI Chatbot Testing System:

# Create ChatTest class
class ChatTest:
    def __init__(self, test_id, question, expected_keyword, actual_answer):
        self.test_id = test_id
        self.question = question
        self.expected_keyword = expected_keyword
        self.actual_answer = actual_answer

    def run(self):
        if self.expected_keyword.lower() in self.actual_answer.lower():
            return "PASS"
        else:
            return "FAIL"

    def report(self):
        return self.test_id + " | " + self.run()


# Create chatbot test objects
c1 = ChatTest("GT01", "What is Python?", "programming", "Python is a programming language")
c2 = ChatTest("GT02", "What is RAG?", "retrieval", "RAG uses document search")
c3 = ChatTest("GT03", "What is Java?", "object-oriented", "Java is an object-oriented language")
c4 = ChatTest("GT04", "What is AI?", "intelligence", "AI simulates human intelligence")
c5 = ChatTest("GT05", "What is SQL?", "database", "SQL is used for database operations")

# Store objects in list
chat_tests = [c1, c2, c3, c4, c5]

# Execute chatbot tests
pass_count = 0
fail_count = 0

for test in chat_tests:
    print(test.report())

    if test.run() == "PASS":
        pass_count += 1
    else:
        fail_count += 1

# Display summary
print("\nTotal:", len(chat_tests))
print("PASS:", pass_count)
print("FAIL:", fail_count)
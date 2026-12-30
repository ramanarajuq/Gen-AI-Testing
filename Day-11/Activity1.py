class BaseTest:
    def __init__(self, test_id: int, test_name: str,
                 test_execution: str, test_status: str):
        self.test_id = test_id
        self.test_name = test_name
        self.test_execution = test_execution
        self.test_status = test_status
        
    def report(self):
        print("Test ID:", self.test_id)
        print("Test Name:", self.test_name)
        print("Test Execution:", self.test_execution)
        print("Test Status:", self.test_status)

class Chatbot(BaseTest):
    def response(self):
        print("Chatbot Response")

class RAG(BaseTest):
    def response(self):
        print("RAG Response")
        
class Agent(BaseTest):
    def response(self):
        print("Agent Response")

c1 = Chatbot(101, "Chatbot Test", "run", "pass")
r1 = RAG(102, "RAG Test", "run", "pass")
a1 = Agent(103, "Agent Test", "not run", "fail")

print("----- CHATBOT -----")
c1.response()
c1.report()

print("----- RAG -----")
r1.response()
r1.report()

print("----- AGENT -----")
a1.response()
a1.report()
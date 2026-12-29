class TestCase:
    def __init__(self,tcid,question,expectedResult,actual):
        self.tcid = tcid
        self.question = question
        self.expectedResult = expectedResult
        self.actual = actual
        
    def report(self):
        print("Test Case : ", self.tcid)
        print("Question : ", self.question)
        print("Expected : ", self.expectedResult)
        print("Actual : ", self.actual)
        print("Status : ", self.evaluate())
        
    def evaluate(self):
        if self.expectedResult.lower() == self.actual.lower():
            return "PASS"
        else:
            return "FAIL"
        
t1 = TestCase("TC001", "What is Java", "Is a programming language", "Iceland in Indonesia")
t2 = TestCase("TC001", "What is Java", "Is a programming language", "Is a programming language")
t1.report()
t2.report()
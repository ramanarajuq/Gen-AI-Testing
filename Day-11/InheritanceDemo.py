class Tester:
    def __init__(self, tester_id, tester_name):
        self.tester_id = tester_id
        self.tester_name = tester_name
    def login(self):
        print("Tester logged in!")
        
    def run(self):
        print("Manual tester is testing some cases.")
        
class ManualTester(Tester):
    def execute_manual_tester(self):
        print("Manual tester is working!")
        
class AutomationTester(Tester):
    def execute_automation_tester(self):
        print("Automation tester is working!")
        
manual = ManualTester(11100, "Raju")
manual.login()
manual.run()
manual.execute_manual_tester()
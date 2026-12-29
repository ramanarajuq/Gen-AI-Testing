# Challenge 3: API Testing System:

# Create APITest class
class APITest:
    def __init__(self, test_id, endpoint, expected_status, actual_status):
        self.test_id = test_id
        self.endpoint = endpoint
        self.expected_status = expected_status
        self.actual_status = actual_status

    def run(self):
        if self.expected_status == self.actual_status:
            return "PASS"
        else:
            return "FAIL"

    def is_successful(self):
        if 200 <= self.actual_status <= 299:
            return True
        else:
            return False

    def report(self):
        return self.test_id + " | " + self.endpoint + " | " + self.run() + " | Successful: " + str(self.is_successful())


# Create API test objects
a1 = APITest("API01", "/students", 200, 200)
a2 = APITest("API02", "/students/10", 200, 404)
a3 = APITest("API03", "/login", 401, 401)
a4 = APITest("API04", "/register", 201, 201)

# Store objects in list
api_tests = [a1, a2, a3, a4]

# Execute API tests
for test in api_tests:
    print(test.report())
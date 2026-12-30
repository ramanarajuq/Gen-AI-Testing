from dataclasses import dataclass

@dataclass
class TestCase:
    test_id: int
    test_title: str
    expected: str
    actual: str
    status: str


test_cases = [
    TestCase(101, "Verify login", "Success", "Success", "Passed"),
    TestCase(102, "Verify login button", "Success", "Not working", "Failed")
]

for test in test_cases:
    print(test)
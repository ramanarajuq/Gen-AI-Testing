test_cases = [
    {"id": "TC01", "priority": 1},
    {"id": "TC02", "priority": 2},
    {"id": "TC03", "priority": 1}
]

for test in test_cases:
    if test["priority"] == 1:
        print(test["id"])
test_cases = [
    {"userId": "admin", "userPass": "admin123"},
    {"userId": "user1", "userPass": "12345"},
    {"userId": "admin", "userPass": "wrong123"}
]

for test in test_cases:
    userId = test["userId"]
    userPass = test["userPass"]

    if userId == "admin" and userPass == "admin123":
        print("PASS")
    else:
        print("FAIL")
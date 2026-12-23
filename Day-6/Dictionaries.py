tc = {"id": "TC-LOGIN-02",
      "expected": "Incorrect password",
      "priority": 1}

print(tc["id"])
tc["status"] = "PASS"
print(tc.keys())
print(tc.get("owner","unassigned"))
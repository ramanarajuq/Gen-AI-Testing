results = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]

passed = results.count("PASS")
percentage = (passed / len(results)) * 100

print("Total Results:", len(results))
print("Passed:", passed)
print("Pass Percentage:", percentage, "%")
results = ["PASS", "FAIL", "PASS"]
count = 0

for i in results:
    if i == "PASS":
        count += 1

print("Pass Count:", count)
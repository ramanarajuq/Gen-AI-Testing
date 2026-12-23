results = [True, False, True, True, False, True, True, False, True, True]

correct = results.count(True)
accuracy = (correct / len(results)) * 100

print("Total Runs:", len(results))
print("Correct Runs:", correct)
print("Accuracy:", accuracy, "%")
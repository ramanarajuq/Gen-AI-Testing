planned = {"TC01", "TC02", "TC03", "TC04", "TC05"}
executed = {"TC01", "TC03", "TC05"}

not_executed = planned - executed

print("Planned but Not Executed:", not_executed)
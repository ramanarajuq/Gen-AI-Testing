
# input req modules
import json

# Create Data
test_cases = [{
    "id": "TC_001",
    "Scenario": "Login page",
    "title": "Verify valid credentials",
    "precondition": "Chrome Browser",
    "test_data": "Username: admin, Password: admin123",
    "steps": "Open-Enter-Click-Check",
    "Expected_result": "Login successful",
    "Actual Result": "Not Run"
}, {
    "id": "TC_002",
    "Scenario": "Login page",
    "title": "Verify invalid credentials",
    "precondition": "Chrome Browser",
    "test_data": "Username: admin, Password: wrong123",
    "steps": "Open-Enter-Click-Check",
    "Expected_result": "Invalid username or password message",
    "Actual Result": "Not Run"
}, {
    "id": "TC_003",
    "Scenario": "Registration page",
    "title": "Verify successful registration",
    "precondition": "Chrome Browser",
    "test_data": "Name: Raju, Email: raju@gmail.com",
    "steps": "Open-Enter-Submit-Check",
    "Expected_result": "Registration successful",
    "Actual Result": "Not Run"
}, {
    "id": "TC_004",
    "Scenario": "Checkout page",
    "title": "Verify successful checkout",
    "precondition": "User logged in and product added to cart",
    "test_data": "Product: Laptop, Payment: UPI",
    "steps": "Open-Cart-Checkout-Pay",
    "Expected_result": "Order placed successfully",
    "Actual Result": "Not Run"
}, {
    "id": "TC_005",
    "Scenario": "Forgot password page",
    "title": "Verify password reset",
    "precondition": "User registered with valid email",
    "test_data": "Email: raju@gmail.com",
    "steps": "Open-Enter email-Submit-Check",
    "Expected_result": "Password reset link sent successfully",
    "Actual Result": "Not Run"
}]

# store data in JSON file
with open("test.json", "w") as f:
    json.dump(test_cases, f, indent=4)

print("Data saved!")

# Load the data from the file
with open("test.json", "r") as f:
    loaded_data = json.load(f)

# display all the data
for li in loaded_data:
    print("ID:", li["id"])
    print("Scenario:", li["Scenario"])
    print("Title:", li["title"])
    print("Precondition:", li["precondition"])
    print("Test Data:", li["test_data"])
    print("Steps:", li["steps"])
    print("Expected Result:", li["Expected_result"])
    print("Actual Result:", li["Actual Result"])
    print("--------------------------")

print("Complete:", loaded_data[4])

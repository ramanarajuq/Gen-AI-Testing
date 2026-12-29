# Test Login API
# Rules:
# 1. username cannot be empty.
# 2. password cannot be empty.
# 3. username must be admin.
# 4. password must be admin@123.

# Test case design:
# TC001 / admin / admin@123 / Login successful
# TC002 / empty / admin@123 / username cannot be empty.
# TC003 / admin / empty / password cannot be empty.
# TC004 / admin / admin@123 / invalid credentials.
# TC005 / adnf / jrer / invalid credentials.

# Test Login API

def login(username, password):

    if username == "":
        return "Username cannot be empty"

    if password == "":
        return "Password cannot be empty"

    if username == "Raju" and password == "Raju@2004":
        return "Login successful"

    else:
        return "Invalid credentials"


# Test Cases

print("TC001:", login("Raju", "Raju@2004"))
print("TC002:", login("", "Raju@2004"))
print("TC003:", login("Raju", ""))
print("TC004:", login("Raju", "Raju@2004"))
print("TC005:", login("adnf", "jrer"))
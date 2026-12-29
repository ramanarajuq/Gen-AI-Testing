# Rules:
# Marks should be between 0 - 100
# Negative marks are inavlid.
# Marks greater than 100 are invalid.

# 1. Create your own class of Exception
# 2. Inherit Parent Class - Exception

class InvalidMarkError(Exception):
    pass

def validate_marks(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarkError("Marks should be between 0 - 100")
    
    print("valid marks")
    
# test
try:
    validate_marks(-20) #has exception
except InvalidMarkError as e:
    print("something went wrong!", e)
# 1. -20 2. 120  3. 47


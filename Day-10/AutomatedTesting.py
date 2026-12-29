def test_division():
    try:
        result = 10/0
    except ZeroDivisionError:
        print("Test Passed : Division by zero")
    else:
        print("Test Failed : Exception not generated")
    finally:
        print("Test execution completed!")
        
        
    test_division()
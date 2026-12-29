#Exception Handling Mechanism: try, except, finally keyword.
#In-build exception classes
#Exception, ValueError, TypeError, ZeroDivisonError, IndexError, KeyError, FileNotFoundError, AttributeError

#Exception Handling Mechanism: try, except, finally keyword.
#In-build exception classes
#Exception, ValueError, TypeError, ZeroDivisonError, IndexError, KeyError, FileNotFoundError, AttributeError

#try:
   # a = int(input("Enter Number 1: "))
   # b = int(input("Enter Number 1: "))
   # c = a/b
   # print("Student Age is : " , c)
#except:
   # print("Something went wrong.")
#finally:
 #   print("I'll always do my job!")

#sample data
#TC1 : 20, TC2 : 10,twenty, TC3 : 20, 0

#Exception Handling Mechanism: try, except, finally keyword.
#In-build exception classes
#Exception, ValueError, TypeError, ZeroDivisonError, IndexError, KeyError, FileNotFoundError, AttributeError

#try:
#    a = int(input("Enter Number 1: "))
 #   b = int(input("Enter Number 1: "))
  #  c = a/b
   # print("Student Age is : " , c)
#except:
 #   print("Something went wrong.")
#finally:
 #   print("I'll always do my job!")

#sample data
#TC1 : 20, TC2 : 10,twenty, TC3 : 20, 0

try:
    a = int(input("Enter Number 1: "))
    b = int(input("Enter Number 1: "))
    c = a/b
except ValueError as e:
    print("Invalid value.", e)
except ZeroDivisionError as e:
    print("Division by zero", e)
else:
    print("Result : ", c)
#sample data
#TC1 : 20, TC2 : 10,twenty, TC3 : 20, 0
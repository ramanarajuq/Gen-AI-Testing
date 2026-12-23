num1 = int(input("Enter Number 1: "))
num2 = int(input("Enter Number 2: "))
num3 = int(input("Enter Number 3: "))

Add = num1 + num2 + num3
Sub = num1 - num2 - num3
Mul = num1 * num2 * num3
Div = num1 / num2

print("Addition: ",Add)
print("Substraction: ",Sub)
print("Multiplication: ",Mul)
print("Divison: ",Div)

A = input("Enter Your Choice:")
if A == 'Add':
    print(f"Addition is: {Add}")
elif A == 'Sub':
    print(f"Substraction is: {Sub}")
elif A == 'Mul':
    print(f"Multiplication is: {Mul}")
else:
    print(f"Divison is: {Div}")

print(Add)

#print(f"Output of {num1}, {num2} and {num3} is {Sub}")
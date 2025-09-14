# Simple Calculator
print("Press 1 for addition")
print("Press 2 for Subtraction")
print("Press 3 for Multiplication")
print("Press 4 for Division")
print("=====================")

choice = int(input("Enter your choice: \n"))
num1 = int(input("Enter the first number:\n"))
num2 = int(input("Enter the second number:\n"))

if choice == 1:
    c=num1+num2
    print("Add",c)
elif choice == 2:
    c=num1-num2
    print("Sub",c)
elif choice == 3:
    c=num1*num2
    print("Multi",c)
elif choice == 4:
    c=num1/num2
    print("Div",c)
else:
    print("Invalid Choice")
    

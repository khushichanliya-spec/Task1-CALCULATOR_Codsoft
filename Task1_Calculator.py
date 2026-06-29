n1 = float(input("Enter First Operand: "))
n2 = float(input("Enter Second Operand: "))

Operator = input("Enter operation to perform: ")

if Operator == "+":
    print("Your Answer =", n1 + n2)

elif Operator == "-":
    print("Your Answer =", n1 - n2)

elif Operator == "*":
    print("Your Answer =", n1 * n2)

elif Operator == "/":
    if n2 == 0:
        print("Cannot divide by zero")
    else:
        print("Your Answer =", n1 / n2)

else:
    print("Wrong operation entered")
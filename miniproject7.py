try:
    n1=int(input("enter the first number: "))
    n2=int(input("enter the second number: "))
    print("choose operation: +, -, *, /")
    op = input("enter operators: ")

    if op == "+":
        print("result:", n1+n2)
    elif op == "-":
        print("result:", n1-n2)
    elif op == "*":
        print("result:", n1*n2)
    elif op == "/":
        print("result:", n1/n2)
    else:
        print("invalid operator")
except ZeroDivisionError:
    print("error: cannot divide by zero")
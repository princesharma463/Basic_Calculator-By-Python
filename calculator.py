print("PYTHON CALCULATOR OPERATION:")
print('Addition(+)')
print('subtraction(-)')
print("Multiplication(*)")
print("Division (/)")
print("Modulus (%)")

#take user input
num1 = float(input("Enter the first Number:"))
operator = input("Enter the Operator : (+ , - , * , / , %): ")
num2 = float(input("Enter the second Number:"))

if operator == "+":
    result = num1 + num2
    print("result" ,result)

elif operator == "-":
    result = num1 - num2
    print("result" , result)

elif operator == "*":
    result = num1 * num2
    print("result" , result)

elif operator == "/":
    result = num1/num2
    print("result",result)

elif operator == "%":
    result = num1%num2
    print("result" , result)

else:
    print("unavailable")



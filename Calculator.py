#Python Calculator

operator = input("Enter the operator to be used +, -, *, /. ")
num1 = float(input("Enter the 1st Number "))
num2 = float(input("Enter the 2nd Number "))

 
if operator == "+":
    result = num1 + num2
    print(result)

elif operator == "-":
    result = num1 - num2
    print(result)

elif operator == "*":
    result = num1 * num2
    print(result)

elif operator == "/":
    result = num1 / num2
    print(result)

else:
    print("You entered the wrong operator dumbass.")


#Conclusion
# Its not the best because there's a loophole when the user inputs alphabets in the operator.
#



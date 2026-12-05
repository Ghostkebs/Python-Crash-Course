# membership operators = used to test whether a value or variable is found in a sequence
#                           (string, list, tuple, set or dictionary)
#                       1. in
#                       2. not in

email = "Zaheer@gmail.com"

if "@" in email and "." in email:
    print("Valid Email")
else:
    print("Invalid Email")
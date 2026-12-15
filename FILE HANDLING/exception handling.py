#exception = an event that interrupts the flow of a program
#               (ZeroDivision, TypeError, ValueError)
#               1.try   2.except   3.finally

try:
    number = int(input("Enter a number: "))
    print(1 / number)

#except Exception: #This is bad practise
#   print("Something went wrong.")
except ZeroDivisionError:
    print("You can't divide by zero PUNNY!")
except ValueError:
    print("Enter only numbers please.")
except Exception:
    print("Something went wrong!")
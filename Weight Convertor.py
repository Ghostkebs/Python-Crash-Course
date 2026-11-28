#Weight Conversion Program

weight = float(input("Enter Your Weight: "))
unit = input("Convert to Kilograms or Pounds? (K or L) ").capitalize()

if unit == "K":
    weight = weight / 2.205
    print(f"{round(weight ,2)} Kilograms.")
elif unit == "L":
    weight = weight * 2.205
    print(f"{round(weight ,2)} Pounds. ")
else :
    print(f"{unit} is invalid. ")
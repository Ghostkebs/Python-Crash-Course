# Temp Conversion Program

temp = float(input("Enter the temperature: "))
unit = input("Is this temperature in Celcius or Fahrenheit (C/F): ").capitalize()

if unit == "C" :
    temp = (9 * temp)/5 + 32
    print(f"The Temperature in Fahrenheit is: {temp}  ")
elif unit == "F" :
    temp = (temp - 32) * 5/9 
    print(f"The Temperature in Celcius is: {temp} ")
else:
    print(f" {unit} is an invalid unit of measurement.")
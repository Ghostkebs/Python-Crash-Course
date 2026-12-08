# Python Compound Interest Calculator

principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter your principle. "))
    if principle <= 0:
        print("Your principle cannot be less than 0. ")
        continue

    rate =float(input("Enter your rate. "))
    if rate <= 0 or rate >=100:
        print("Your rate is invalid.")
        continue

    time = float(input("Enter the time. "))
    if time <= 0 or time >= 100:
        print("Invalid time.")
        continue
    
    else:
        break

Amount = principle * pow((1 + rate/100), time)
Interest = Amount - principle

print(f" Your interest is {Interest}  and the total amount is {Amount}$ ")

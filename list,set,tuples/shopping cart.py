# Shopping cart program

foods = []
prices = []
total = 0

while True:
    food = input("Enter the food of your choice: (q to quit.) ").lower()
    if food == "q":
        break
    else:
        price = float(input(f"Enter the price of {food}: "))
        foods.append(food)
        prices.append(price)
    
    


print("------------YOUR CART---------------")

for food in foods:
    print(food,)

for price in prices:
    total += price

print(f"Your total is ${total} ")

print("-----------Thank you for shopping with us!--------------------")
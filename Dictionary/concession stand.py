# CONCESSION STAND PROGRAM 

menu = {"chapo": 20,
        "pizza": 900,
        "fries": 120,
        "soda": 50,
        "popcorn": 50,}

cart = []
total = 0


print("--------MENU----------")
for key , value in menu.items():
        print(f"{key}: KSH{value:.2f}")
print("------------------------")      


while True:
    food = input("Enter your order: (q to quit)").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
    else:
         print:(f"{food} is not on the menu. Please try another meal.")    

print("--------Your Order--------")
for food in cart:
     total += menu.get(food)
     print(food, end=" ")

print()
print(f"Your Total is KSH{total:.2f} ")
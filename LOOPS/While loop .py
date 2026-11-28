# while loop = Execute some code WHILE some condition remains true

#name = input("Enter your name: ")

#while name == "" :
 #   print("You did not enter your name!")
  #  name = input("Enter your name: ")

#print(f"Hello {name}!")


age = int(input("Enter your age: "))


while age < 0 or age >100:
    print("Invalid age punny ass!")
    age = int(input("Enter your age: "))

print(f"you are {age} years old!")

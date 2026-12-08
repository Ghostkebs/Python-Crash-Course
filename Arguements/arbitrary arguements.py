# *args  = allows you to pass multile non-key arguements
# **kwargs = allows you to pass multiple key word arguements
#              *unpacking operator
#               1. positional 2. keyword 3. keyword  4. arbitrary

#def add(*args):# args makes it to add any number of arguements
 #   total = 0
  #  for arg in args:
   #     total += arg
    #return total


#print(add(2, 3, 4))

#def display_name(*args):
 #   for arg in args:
  #      print(arg, end=" ")

#display_name("John", "Doe", "is", "a", "developer")

#def print_address(**kwargs):
 #   for key, value in kwargs.items():#dictionaries
  #      print(f"{key}: {value}")


#print_address(street="421 Chicago",
#             city="Michigan",
#            state="MI",
#           zip="12345")

def shipping_label(*args,**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")

shipping_label(Name="John Doe", 
               address="123 Main St",
             city="Anytown", 
               state="CA", 
               zip="12345", 
               country="USA")
# keyword arguements = an arguement preceded by an identifier
#                     helps with readability
#                    order of arguements doesn't matter
#                1.positional , 2. default, 3. keyword, 4. arbitrary


#def hello(greeting,title,first,last):
 #   print(f"{greeting} {title} {first} {last}")

#hello("Hello","John","Doe","Mr.")
#hello("Hello",first="John",last="Doe",title="Mr.")

#for x in range(1,11):
#    print(x, end="  ")

def get_phone(country,area,first,last):
    return f"{country}-{area}-{first}-{last}"

phone_num = get_phone(country="+1",area="123",first="456",last="7890")

print(phone_num)
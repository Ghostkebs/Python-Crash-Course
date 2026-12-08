#    validate user input exercise 
# 1. username is no more than 12 characters
# 2. username must not contain spaces 
# 3. username must not contain digits

username =input("Enter your username: ")

if len(username) > 12 :
    print("Please enter a username with less than 12 characters")
elif username.find(" ") == 1:
    #elif not username.find(" ") == -1:
    print("Please enter a username with no space. ")
elif not username.isalpha() :
    #elif not username.alpha() :
    print("Please enter a username containing only alphabets. ")
else:
    print(f"Welcome Home {username} ")
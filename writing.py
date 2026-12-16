# Python writing files (.txt, .json, .csv)
import json
#txt_data = "I love animation"
#file_path = "C:\\Users\\Admin\\Desktop\\aladin.txt"

#employees =["Thragg",
 #           "Nolan",
  #          "Mark"]

employee={
    "name" : "spongebob",
    "age" : 30,
    "job" : "cook"
}

file_path = "C:\\Users\\Admin\\Desktop\\aladin.json"

try:
   with open(file_path, "a") as file:
      json.dump(employee, file)
      print(f"json file '{file_path}' was created")
except FileExistsError:
   print("This file already exists!")


'''
try:
    with open(file_path, "a") as file:
        for employee in employees:
            file.write("\n" + employee)
        print(f"txt file '{file_path}' was created. ")
except FileExistsError:
    print("This file already exist!")'''
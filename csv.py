import csv

employees = [["Name", "Age", "Job"],
             ["Nolan", 40, "Omniman"],
             ["Mark", 21, "Invincible"],
             ["Debby", 39, "Unemployed"],
             ["Cecil", 59, "CIA"]]

file_path = "C:\\Users\\Admin\\Desktop\\aladin.csv"

try:
    with open(file_path, "x", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(employees)
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("That file exists.")
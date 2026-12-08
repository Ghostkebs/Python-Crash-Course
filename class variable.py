#class variable = Shared among all instances of a class
#               Defined outside the constructor
#              Allow you to share data among all objects created from the class

class Student:

    class_year = 2024 #class variable
    num_students = 0 #class variable

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Student.num_students += 1 #increment the class variable
        

student1 = Student("Zaheer", 20)
student2 = Student("Bob", 22)
student3 = Student("Alice", 21)
student4 = Student("Anderson", 40)

print(f"My graduating class of {Student.class_year} has {Student.num_students} students.")


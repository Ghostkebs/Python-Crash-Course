# Static methods  =  A method that belongs to class rather than any object from that class (instance)
#                    Usually used for general utllity functions

#  Instance methods = Best for operations on instances of the class (objects)
#  Static methods = Best for utility functions that do not need access to class data 

class Employee:

    def __init__(self, name, position):
        self.name = name
        self.position = position

    def get_info(self):
        return f"{self.name} : {self.position}"

    @staticmethod
    def is_valid_position(position):
        valid_position = ["Manager","Cook", "Janitor"]
        return position in valid_position

employee1 = Employee("John", "Manager")
employee2 = Employee("Jane", "Cook")
employee3 = Employee("Jack", "Janitor")


print(employee1.get_info())  # John : Manager
print(Employee.is_valid_position("Manager"))  # True
print(Employee.is_valid_position("CEO"))  # False
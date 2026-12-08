# List Comprehension = A concise way to create list in python
#                       Compact and easier to read than traditional loops
#                       [expression for value in iterables if condition]

#fruits = ["apple", "oranges","banana", "coconut"]
#fruits = [fruit[0] for fruit in fruits ]
#fruits = [fruit[0] for fruit in fruits ]
#print (fruits)

numbers = [1,-2,-3,-4,-5,-6]
positive =[num for num in numbers if num >= 0]
negative =[num for num in numbers if num <= 0]
odd =[num for num in numbers if num %2 == 1]
even =[num for num in numbers if num %2 == 0]


grades = [85,60,20,50 ,90,59]
passing_grades = [grade for grade in grades if grade >= 60]

print(passing_grades)
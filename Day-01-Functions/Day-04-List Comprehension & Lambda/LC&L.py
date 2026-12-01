# List comprehension = is a concise way to create lists in Python.
#                      compact and easier to read than traditional for loops.
#                      [expression for value in iterable if condition ]

# doubles = []
# for x in range (1,11):
#     doubles.append(x)
# print(doubles) 

from numpy import add


doubles = [ x*2  for x in range(1,11) ] 
triples = [x*3 for x in range(1,11)] 
squares = [ x*x for x in range (1,11)]

numbers = [ 1 , 2 , 3 , 4 , -5 , -7 , -3 , 10 ]
positiav_nums = [num for num in numbers if num >= 0 ]
negative_nums = [ num for num in numbers if num < 0 ]
even_nums  = [ num for num in numbers if num %2 == 0]
odd_nums = [num for num in numbers if num %2==1]

grades = [95,85,50,70,65,60,10,99]
passing_grades = [grade for grade in grades if grade >= 65  ]

numberss = [10, -5, 8, -3, 0, 7, -2 , 0]
pos_neg_num = ["Positive" if num > 0   else "Zero" if num == 0 else "Negative" for num in numberss ]



frutis = ["apple" , "banana" , "Kiwi" , "Mango"]
upper_case  = [fruit.upper()  for fruit in frutis ]
fruit_chars = [fruit[0]  for fruit in frutis]

print (doubles)
print (triples)
print (squares) 
print(positiav_nums)
print(negative_nums)
print(even_nums)
print(odd_nums)
print(passing_grades)
print(upper_case)
print(fruit_chars)
print(pos_neg_num)


students = {
    "Emad": 85,
    "Saif": 55,
    "Tasneem": 92,
    "Youssef": 60,
    "Mahmoud": 45
}

failed_students = [name for name, grade in students.items() if grade <= 60]
print(failed_students)

failed_students = list(filter(lambda student : students[student] <=60 , students))      
print(failed_students)

bouns = list(map(lambda student : students[student] +5 ,students))
print(bouns) 

multiply_lambda = lambda x, y: x * y
print(multiply_lambda(10, 5))
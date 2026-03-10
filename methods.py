Numbers4= "bola"
print(dir(Numbers4))

Name = "bola is a girl"
print(dir('Name'))
capitalized_name = Name.upper()

#dictionaries

students = {
    "Name":"alice",
    "Age": 21,
    "Major" : "computer science"
}
print(students)

students["Name"] = "Bola"

print(students)

students["Age"] = 50
print(students)

students['major'] = "computer science"
print(students)
print(students["Major"])
print(students["Age"])
print(students["Name"])

Major = students.get("Major")
print(Major)
Age =students.get("Age")
print(Age)

city = students.get("city")


students[city] = "ibadan"
print(students)


new_data = {"gpa":3.8, "city":"los Angeles"}
students.update(new_data)
print(students)

person = 'john', 30, 'engineer'
print(person)

name, age, profession =person
print(name, age, profession)
print(name)

my_list = [10,20,30]
a, b , c = my_list
print(my_list)
print(a, b, c)

#assignment
empty_dict = {}
print(empty_dict)
new_data = {
    "protein":"beans",
    "carbohydrate":"rice",
    "fat and oil":"oil",
    "vitamins":"orange",
    "minerals": "milk"
}
empty_dict.update(new_data)
print(empty_dict)

students = {
    "Name":"kikelomo",
    "Age": 50,
    "Course": "Data Analysis"
}

print(students)
students["Course"] = "Engineering"
print(students["Course"])
print(students)

date = 2004, 'july', 7
YYY, MMM, DDD = date
print(YYY, MMM, DDD)


numbers = [1,2,3,4,5,6,7,8,9,10]
even_numbers = [num for num in numbers if num % 2 == 0]
print(even_numbers)

numbers=[1,2,3,4,5,6,7,8,9,10]
even_numbers=numbers[1:10:2]
print(even_numbers)
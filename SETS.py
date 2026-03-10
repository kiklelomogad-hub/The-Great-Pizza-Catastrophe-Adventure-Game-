numbers = {1,2,3,4,5}
unique_names = ("bob", 'charlie')
print(numbers,unique_names)

tp1 = (1,2,3,4,5)
list1 = list (tp1)
print(list1)

set1= {1,3,5,6,8}
set1.update('7')
print(set1)

set1.add(7)
print(set1)

set1= {1,3,5,6,8}
set2 = {"two", 9, 9.1, 8}
set3 = set1.union(set2)
print(set3)

print(dir(set1))
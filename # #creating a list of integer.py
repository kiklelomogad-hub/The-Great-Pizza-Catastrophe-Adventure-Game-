# #creating a list of integer
# numbers = [1,2,3,4,5,]
# print(numbers)

# #creating a list of strings
# fruits = ['apple','banana','orange']
# print(fruits)
# #changing an element
# fruits[1]='grape'
# print(fruits)
# #accessing list element
# second_fruit = fruits[1]
# print(fruits)
# #adding an element to the end of list
# fruits.append('kiwi')
# print(fruits)
# #inserting an element to a specific position
# fruits.insert(1,'mango')
# print(fruits)
# #removing an element by value
# fruits.remove('grape')
# print(fruits)
# #removing an element by index
# removed_fruits = fruits.pop(2)
# print(fruits)
# print(removed_fruits)
# #deleting an element by index
# del fruits[0]
# print(fruits)

#list slicing
numbers = [0,1,2,3,4,5,6,7,8,9]
#getting a slice from index 2 to 5(exclusive)
slice1 = numbers[2:5]
print(slice1)
#getting a slice from the begining to index 3(exclusive)
slice2 = numbers[:3]
print(slice2)
#getting a slice from index 6 to end
slice3 = numbers[6:]
print(slice3)
#getting a slice with a step of 2
slice4 = numbers[1:8:2]
print(slice4)
#reversing a list using slicing
reversed_list = numbers[::-2]
print(reversed_list)

slice5= numbers[:9]
print(slice5)

slice6 = numbers[0:9:2]
print(slice6)

slice7 = numbers[::2]
print(slice7)

reversed_list = numbers[-9:-1:-1]
print(reversed_list)


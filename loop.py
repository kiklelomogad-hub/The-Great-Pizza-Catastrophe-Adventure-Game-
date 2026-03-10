numbers= [1,2,3,4,5]
for Y in numbers:
    print(Y)
    
message = "hello"
for Y in message:
    print(Y)
    
numbers = [1,2,3,4,5]
odd_number = [num for num in numbers if num % 2 == 1]
print(odd_number)

for i in range (5):
    print (i )
    
for i in range(2,10,2):
    print (i)
    
for i in range(1,6):
    print(i)
    
#Nested for loops
list1=[1,2,3]
list2=['a','b','c']
for item1 in list1:
    for item2 in list2:
        print(item1,item2)

#while loop
number = 25
while number==25:
    print('number is 25')
    
count = 0
while count < 5:
    print(count)
    count +=1
    
count = 0
item =[]

while count < 5:
    item1 = input('what do you want to get?\n')
    item.append(item1)
    count +=1
    
print(item)

count = int(input('how many items?'))
count2 = 0
item =[] 
while count2 < count:
    item1 = input('what do you want to get?\n')
    item.append(item1)
    count2 +=1
    
print(item)



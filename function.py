# num1 = 57
# num2 = 34
# def total(num1,num2):
#     return num1+num2
# print(total(57,34))

# d
# name = input('tell me your name\n')
# if name =='sola':
#         print('name', 'is a student')
# else:
#         print('name', 'is not a student')
        
        #ASSIGNMENT
# def greet(Name):
#     return 'HELLO'  +   Name
# print (greet('samuel'))


# def circumference (radius):
#     pi = 3.142
#     total = 2 * pi * radius
#     return total
# answer = circumference(7)
# print('THE CIRCUMFERENCE OF THE CIRCLE IS:', answer )


# original = 20
# while True:
#     guess = int(input('guess a number\n'))
#     if original > guess:
#         print('try again')
#     elif original < guess:
#         print('your guess is greater than the original number')
#     else:
#         print('you are correct')
#         break
    
    
# color = str(input('put a color\n'))

# def traffic_light(color):
#         if color == "red":
#             print("stop")
#         elif color == "yellow":
#             print("ready")
#         elif color =="green":
#             print("go")
#         else:
#             print("invalid color")
# traffic_light(color)
    
# def greet():
#     print('hello')
# greet()

# def greet(username):
#     print(f"hello {username}")
# greet ("Alice")

# def describe(name,age,occupation):
#     print(f"name:{name}, age:{age},occupation:,{occupation}")
# describe ("daniel",22,"lawyer")
    
# def power(base,exponent= 2):
#     result = base ** exponent
#     return result
# total = power(6)
# print (total)


def guess_game():
    original = 20
    while True:
        guess = int(input('guess a number\n'))
        if original > guess:
            print('try again')
        elif original < guess:
            print('your guess is greater than the original number')
        else:
            print('you are correct')
            break
    
guess_game()
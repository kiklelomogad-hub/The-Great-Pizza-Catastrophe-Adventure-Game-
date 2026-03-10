# Day = 'tuesday'
# if Day == 'wednesday':
#   print("we are in class") 
# else:
#     print("we are not in class")
    
# temp = 25
# if temp > 30:
#         print('it a hot day')
# elif temp > 20:
#         print('it is a warm day ')
# else:
#         print('it is a cool day')

# temp = 25
# hum = 60

# if temp > 20:
#     print("it a warm day")
#     if hum > 70:
#         print("it is also humid")
#     else:
#         print('it is a cool day')
   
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
    
   

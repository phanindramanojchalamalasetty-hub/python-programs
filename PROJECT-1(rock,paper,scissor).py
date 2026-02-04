import random
rock=1
paper=2
scissor=3
list=[1,2,3]
user=int(input('Enter your choice between 1 to 3 :'))
if(user<1 or user>3):
    print('Invalid input')
    exit()
if(user==1):
    print('user=🪨')
elif(user==2):
    print('user=📄')
else:
    print('user=✂')

computer=random.choice(list)
if(computer==1):
    print('computer=🪨')
elif(computer==2):
    print('computer=📄')
else:
    print('computer=✂')
if((user==1 and computer==2)or(user==2 and computer==3)or(user==3 and computer==1)):
    print('computer is the winner')
elif((user==1 and computer==3)or(user==2 and computer==1)or(user==3 and computer==2)):
    print('user is the winner')
elif(user==computer):
    print('Tie')
#else:
 #   print('Invalid input')
"""
if(user>computer):
    print('User is the Winner')
elif(user<computer):
    print('Computer is the Winner')
else:
    print('Tie')
"""

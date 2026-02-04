import random
toss=['head','tail']
choices=input('enter your choice head or tail :').lower()
if ((choices != 'head') and (choices != 'tail')):
    print('wrong input')
    exit()
else:
    a=random.choice(toss)
    print(a)
    if(choices==a):
        print('🎉 You WON the toss')
    else:
        print('😢 You LOSE the toss')

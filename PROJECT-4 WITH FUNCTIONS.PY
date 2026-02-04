import random

def reduce_count(chance_count):
    chance_count -=1
    print(f'YOU HAVE {chance_count} CHANCE REMAINING')
    print('RETRY')
    return chance_count

def correct_word(check_word):
    print(f'THE WORD YOU GUSSED {gussed} IS CORRECT')
    print('CONGRULATIONS ! YOU WON')
    
    
print('WELCOME TO GUESS THE WORD GAME')
words = [
    "apple", "banana", "orange", "grapes", "mango",
    "tiger", "lion", "elephant", "zebra", "giraffe",
    "python", "java", "coding", "program", "debug",
    "school", "college", "teacher", "student", "library",
    "river", "mountain", "forest", "desert", "ocean",
    "chair", "table", "window", "door", "bottle",
    "music", "dance", "guitar", "piano", "drums",
    "happy", "smile", "laugh", "dream", "peace"
]
word=random.choice(words)
list1=[]
for i in word:
    list1.append(i)
random.shuffle(list1)
#print(list1)

shuffled_word="".join(list1)
#print(shuffled_word)
print(f'shuffled word = {shuffled_word}')

chance_count=2
print('YOU HAVE 2 CHANCES IF THE CHANCES YOU LOST THE GAME')
gussed=input('ENTER THE WORD YOU GUSSED : ').lower()
if word == gussed:
    check_word=1
    correct_word(check_word)
    '''
    print(f'THE WORD YOU GUSSED {gussed} IS CORRECT')
    print('CONGRULATIONS ! YOU WON')
    '''

else:
    print('INCORRECT GUESS')
    chance_count=reduce_count(chance_count)
    #print(f'YOU HAVE {chance_count} CHANCE REMAINING')
    #print('RETRY')
    
    '''
    chance_count-=1
    print(f'YOU HAVE {chance_count} CHANCE REMAINING')
    print('RETRY')
    '''
    
    gussed=input('ENTER THE WORD YOU GUSSED : ').lower()
    if word == gussed:
        check_word=1
        correct_word(check_word)
        
        '''
        print(f'THE WORD YOU GUSSED {gussed2} IS CORRECT')
        print('CONGRULATIONS ! YOU WON')
        '''
        
    else:
        print('INCORRECT GUESS')
        chance_count=reduce_count(chance_count)
        #print(f'YOU HAVE {chance_count} CHANCE REMAINING')
        #print('RETRY')
        '''
        chance_count-=1
        print(f'YOU HAVE {chance_count} CHANCE REMAINING')
        '''
        if(chance_count == 0):
            print('YOU LOST THE CHANCES ')
            print('YOU LOST THE GAME')
            print('SORRY ! BETTER LUCK NEXT TIME')    

import random
letters=['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z','a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s'
         ,'t','u','v','w','x','y','z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','@','#','$','%','^','&','*','(',')']
print('WELCOME TO THE PASSWORD GENERATOR')
noofletters=int(input('ENTER THE NUMBER OF LETTERS YOU WANT IN YOUR PASSWORD :'))
noofnumbers=int(input('ENTER THE NUMBER OF NUMBERS YOU WANT IN YOUR PASSWORD :'))
noofsymbols=int(input('ENTER THE NUMBER OF SYMBOLS YOU WANT IN YOUR PASSWORD :'))
password=[]
for i in range(1,noofletters+1):
    char=random.choice(letters)
    print(char)
    password.append(char)
for i in range(1,noofnumbers+1):
    num=random.choice(numbers)
    print(num)
    password.append(num)
for i in range(1,noofsymbols):
    sym=random.choice(symbols)
    print(sym)
    password.append(sym)
print(password)    
random.shuffle(password)
print(password)
'''
final_password = ''.join(password)
print("PASSWORD = " + final_password)
'''
...#WITHOUT USING JOIN FUNCTION...
final_password=''#CREATING AN EMPTY STRING
for i in password:
    final_password+=i
    print(final_password)
print(f'PASSWORD = {final_password}')    

                



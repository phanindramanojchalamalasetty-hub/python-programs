print('Hello ! Welcome to pizza world')
print("Please select the pizza size you want ")
size=int(input('small :1,medium :2,large :3 \n select size :'))
 
if(size==1):
    print('you choose Small = 100 rs')
    bill=100

elif(size==2):
    print('you choose Medium = 200 rs')
    bill=200

elif(size==3):
    print('you choose Large = 300 rs')
    bill=300
else:
    print('you have not selected in the given list')
    bill=0
    exit(0)
    

     
pepperoni=input('Do you need extra pepperoni yes or no :')

if(pepperoni=='yes'):
    
              if(size==1):
                     Total_bill=bill+30
              elif(size==2 or size==3):
                     Total_bill=bill+50

else:
           print('No pepperoni')
           Total_bill=bill



cheese=input('want extra cheese yes or no :')

if(cheese=='yes'):
              print(f'Total bill ={Total_bill+20}rs')

else:
             print(f'Total bill={Total_bill}rs')

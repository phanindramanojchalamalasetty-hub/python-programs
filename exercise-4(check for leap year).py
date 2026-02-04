
"""
year=int(input('Enter the year to check for leap year :'))
if((year%4==0 and year%100!=0) or year%400==0):
    print(f'The year you entered {year} is a leap year')
else:
    print(f'The year you entered {year} is not a leap year')
"""
year=int(input('Enter the year to check for leap year :'))
if(year%4==0):

     if(year%100==0):

          if(year%400==0):
                 print('leap year')
          else:
               print('not a leap year')
     else:
          print('leap year')
else:
    print('not a leap year') 

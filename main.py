# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 11:09:18 2026

@author: mehregano
"""

print("welcom to this application")
print ("***************************")
print("pleaas enter your choice:"
      "1:deposit"         
      "2:withdrow"       
      "3:transfer")
try:
    


    num=input("enter choice:")

    if num=="1":
        from functionl8 import deposit
        result=deposit(10000,2000)
        print(f"your balance is {result}")
    elif num=="2":
        from functionl8 import withdraw
        result=withdraw(10000, -30)
        print(f"your balance is {result}")    
    elif num=='3':
        from functionl8 import transfer
        result=transfer(50000,60000,)
        print(f"total deduction is {result[0]}")
        print(f"your balance is {result[1]}")
    else:
        print("not valid")

except ValueError:
    print("insert correct value")
except ZeroDivisionError:
    print("number cant be zero")
except TypeError:
    print("insert number")
    
    
finally:
    print("have a good day")
    
    
        
    
    
    
    
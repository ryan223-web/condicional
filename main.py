n=int(input("enter a number: "))
if(n < 0):
    print("Negative number")
elif(n >0):
    print("Positive number")
else:
    print("error")





cp=int(input("enter cost of price: ")) 
sp=int(input("enter selling price: "))
if(sp > cp):
   print("profit")
elif(cp > sp):
   print("loss")

x=int(input("enter a age: "))
if(x >= 18):
         print("you can vote")
else:
         print("you cannot vote")

if(x % 2 == 0):
         print("even number")
else:
         print("odd number")
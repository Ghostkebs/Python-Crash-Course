# default arguements = A default value for certain parameters
#                      default is used that arguement is omitted
#                      make your functins more flexible, reduces # of arguements
#                      1.positional , 2. default, 3. keyword, 4. arbitrary

#def net_price(list_price, discount=0, tax=0):
 #   return list_price - discount + tax

#print(net_price(100,10)) # 95

import time

#def count(start,end):
 #   for x in range(start, end+1):
  #      print(x)
 #       time.sleep(1)
   # print("Wake Up!")

#count(1,10)



def count(start, end):
    for x in range (start, end+1):
        print(x)
        time.sleep(1)
    print("Wake Up!")

count(15,30)
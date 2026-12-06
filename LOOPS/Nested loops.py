#nested loop = A loop within another loop(outer, inner)
            #outer loop:
                #inner loop:


rows = int(input("Enter the number of rows: "))
columns = int(input("Enter the number of column: "))
symbol = input("Enter the symbol to be used to represent: ")

for x in range (rows):
    for y in range(columns):
        print(symbol, end=" ")
    print( )

 

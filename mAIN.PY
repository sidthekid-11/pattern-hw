rows = int(input("Enter number of rows: "))

i = 1 #from siddhant it is an empty variable
while i <= rows:
    
    j = 1
    while j <= rows - i:
        print(" ", end = "")
        j += 1
    
    k = 1
    while k <= i:
        print("*", end="")
        k += 1
    
    print()
    i += 1
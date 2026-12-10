#TableAndTriangle

"""This program will prompt a user for the number of rows and columns and construct two tables out of them"""

rows = int(input("Enter number of rows:"))
columns = int(input("enter number of columns"))


if rows > 80:
    print("number of rows must be less than or equal to 80.")

if columns > 80:
    print("number of columns must be less than or equal to 80.")

if 1 <= rows <= 80:
    
    if 1 <= columns <= 80:
        
        print(f"The folowing rectangle has {rows} rows and {columns} columns:")
        
        for counter in range(rows):
            for counter2 in range(columns):
                print("*", end= "")
            print()
        
        print(f"The folowing triangle has {rows} rows:")    
        
        
        for counter in range(rows):  # for triangle
            
            for counter2 in range(rows):
                print("*", end = "")
                
            rows -= 1
            
            print()
        
    elif columns  < 1:
        print("Number of columns must be greater than 0")
        
        

elif rows < 1:
    print("Number of rows must be greater than 0.")


#Factors.py


"""This pr0gram will find the factors of a number and other numbers with a changing incriment"""


num = int(input("Enter starting number:"))
inc = int(input("Enter increment:"))
rows = int(input("Enter number of rows:"))

i = 1

n = 1


print("Number \t Factors")
    


while n <= rows:
    
    print(num, "\t\t\t", end="")
    
    while i <= num:
        
       if num % i == 0:
          
           factors = num / i 
           
           print( i , " ", end="")
           
       i += 1
       
    print("")
       
    
    i = 1
    
    num += inc
    
    n += 1

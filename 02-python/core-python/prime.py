num = 7
x = num // 2 # For some num > 1, start at half 
while x > 1:  
    if num % x == 0: # Remainder 0? Factor found  
        print(num, 'has factor', x)  
        break # Exit now and skip else
    x -= 1 
else: # Normal exit, when x reaches 1  
    print(num, 'is prime')
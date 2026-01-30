def reverse(x: int):
    n = abs(x)
    rev = 0 
    while n!= 0 :
        remainder = n % 10 
        rev = rev * 10 + remainder 
        n = n //10 
    if rev > 2**31 -1 :
        return 0 
    return -rev if x < 0 else rev 


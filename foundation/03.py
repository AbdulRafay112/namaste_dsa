def is_palindrome(x: int) -> bool:
    if x < 0 :
        return False 
    x_copy = x
    rev = 0 
    while x > 0 :
        remainder = x % 10 
        rev = rev * 10 + remainder 
        x = x//10 
    return x_copy == rev 
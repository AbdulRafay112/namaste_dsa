# return the second largest element of the array , array must contain atleast two elements , if all elements are equal, return no second largest found , 
def second_larg(arr: list[int]) -> float | str:
    if len(arr) < 2 :
        return "array must contain atleast two numbers"
    first = second = float("-inf")
    for num in arr:
        if num > first :
            second = first 
            first = num 
        elif num > second and num != first :
            second = num 
    if second == float("-inf"):
        return "no second largest found"
    return second  


arr = [3,3,3]
print(second_larg(arr))
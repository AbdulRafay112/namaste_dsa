# count negative numbers in an array 
def count_negative(arr: list[int])->int:
    negative_count = 0 
    for num in arr:
        if num < 0 :
            negative_count += 1 
    return negative_count
print(count_negative([-1,2,-3,94,-2]))
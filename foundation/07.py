# find largest number in an array 
def find_largest(arr: list[int])->int:
    largest = arr[0]
    for num in arr:
        if num > largest:
            largest = num 
    return largest
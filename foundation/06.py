# smallest number in an array 
def find_smallest(arr: list[int])->int:
    smallest = arr[0]
    for num in arr:
        if num < smallest:
            smallest = num 
    return smallest 
print(find_smallest([2,3,4,0,1]))
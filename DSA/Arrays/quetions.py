# Given an array, print all elements of the array.
# Array traversal
arr = [2,4,6,8,45]
for i in range(len(arr)):
    print (arr[i])


# Insert element 25 at index 2 in the array.
arr = [2,4,6,8,45]
arr.insert(2,25)
print(arr)

# Delete element 30 from the array.
arr = [ 10,20, 30, 40 ,50]
arr.remove(30)
print(arr)

arr.pop(3)# it delete by the index method
print(arr)

#Find Maximum and Minimum
# Find the maximum and minimum element in an array.

arr = [10,30,24,56,70]
maximum = arr[0]
minimum = arr[0]

for num in arr:

    if num > maximum:
       maximum = num

       
    if num < minimum:
        minimum = num


print("maximum:", maximum)
print("minimum:", minimum)


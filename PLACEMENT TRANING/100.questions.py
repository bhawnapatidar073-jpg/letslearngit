# #        questions of array 
# # traversal of array 
# arr = [10, 20, 30, 40, 50]
# for i in range(len(arr)):
#     print(arr[i])
# # insert element in array
# arr = [10, 20, 40, 50 , 78]
# arr.insert (2, 39)
# print(arr)

# # delete elements in array 
# arr = [ 1, 2, 4,  5,  6, 7]
# arr.remove(2)
# print(arr)
# # another method 
# arr.pop(2)
# print(arr)

# # maximum and minimum 
# arr = [ 10 , 30, 50, 89, 47, 99, 45]
# max = arr[0]
# min = arr[0]

# for num in arr:
#     if num > max:
#         max = num
#     if num < min:
#         min = num

# print("maximum number is :", max)
# print("minimum number is :", min)

# # reverse an array
# arr = [ 10, 30, 50, 78, 89]
# reverse_arr = arr[: : -1]

# print(reverse_arr)
# #  using slicing  { reverse }
# arr = [ 10, 20, 30, 40, 50, 56,78]

# start = 0
# end = len(arr)-1

# while start < end:
#     arr[start], arr[end]= arr[end],arr[start]

#     start += 1
#     end -= 1

# print(arr)

# # second largest element 
# arr = [ 10, 30, 45, 23, 67, 88, 53]
# first = second = float('-inf')

# for num in arr:
#     if num > first:
#         second = first
#         first = num
#     elif num > second  and num !=  first:
#         second = num
# print("second largest number is :", second )
# print(first ) # dono hi ek sath largest nikal diya . exams ke according . 

# # remove duplicate numbers 
# arr = [1, 2, 6, 4, 5, 9, 5, 8, 3, 4, 5]
# unique = []
# for num in arr:

#     if num not in unique:
#         unique.append(num)

# print("the unique num is :", unique)


    #  code for string 

#  string traversal
s = 'Bhawna '
for ch in s:
    print(ch)

# using index 
for i in range (len(s)):
    print(s[i])

# reverse a string 
s = 'python'
reversed_string = s[: : -1]
print(reversed_string)
print("another method ")

s = 'ganga_maiya'
reversed_s = ""
for ch in s:
    reversed_s = ch + reversed_s
print(reversed_s)

# palindrome check 
# madam = madam 
s = "madam"
# this is using slicing method. 
if s == s[: : -1]:
    print("it is palindrome.")
else:
    print("it is not a palindrome.")
    # this is basically without slicing. 
s = "madam" 
start = 0
end = len(s) - 1
flag = True
while start < end:
    if s[start] != s[end]:
        flag = False
        break
    start += 1
    end -= 1
if flag:
    print("madam word is palindrome.")
  
else:
    print("it is not a palindrome.")

# anagram check 
            #  using sorting 
s1 = 'listen'
s2 = 'silent'

if sorted(s1) == sorted(s2):
    print("It is anagram.")
else:
    print("it is not anagram.")
         
        #   using frequency dictionary .
3
s1 = "listen"
s2 = "silent"

count = {}

# If lengths are different, they can't be anagrams
if len(s1) != len(s2):
    print("Not anagram")
else:
    # Count characters in s1
    for ch in s1:
        count[ch] = count.get(ch, 0) + 1

    # Check characters in s2
    for ch in s2:
        if ch not in count or count[ch] == 0:
            print("Not anagram")
            break
        count[ch] -= 1
    else:
        # This else belongs to the for loop.
        # It runs only if the loop finishes without a break.
        print("Anagram")
# frequency count of characters 









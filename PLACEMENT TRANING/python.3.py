

# Exception Handling :-DAY 7 
# try:
#     x = int(input("Enter a number:"))
#     print(10/x)
# except ZeroDivisionError:
#      print(x==0)
# except ValueError:
#      print("you are using string :")

# except Exception:
#      print("IT HANDLE ALL EXCEPTION :")
# # finally:
# #      prin
# # t("last block of code it always run :")
# # Finally block me jo bhi code hoga wo run hoga hi , chahe usme error ho ya nahi..

# else:
#      print("last block of code it always run and processed successfully :")
# #  RAISE VALUR Eerror
# def set(age):
#     if age < 0:
#         raise ValueError("Age cannot be negative.")
#     print(f"Age set to {age}")

# try:
#     set(-5)
# except ValueError as e:
#     print(e)
# # MATH RANGE ERROR:-
# import math
# try:
#     result = math.exp(1000)  # Exponential function with a large argument
# except OverflowError as e:
#     print(e)


# # INDEX ERROR-
# my_list = [1, 2, 3 ]

# try:
#     element = my_list[5]
# except IndexError as e:
#     print(e)

# memory mNAGEMENT 
# IN STACK WE STORE LOCAL VARIABLES AND REFERENCE VARIABLE
# the diference Bw "==", and "is" 
# X = 10
# print(id(x))

# a = [1, 2]
# b = [1,2]
# print( a==b )
# print( a is b )

# a = 10
# b = 10
# print( a==b )
# print( a is b )

# print(id(a))
# # print(id(b))

# DAY 8 OF PLACEMENT TRAINING:-
# arrays and string 

# arr  = [10, 20, 30, 40, 50]
# reversed = arr[: : -1]

# print(arr)
# print(reversed)
# print(len(arr))
# sum = 0
# for i in arr:
  
#   sum += i
#   average = sum/len(arr)
# print("average =",average)

# RUNNING SUM OF ARRAYS :-
# arr = [2, 4, 6, 5]   .......> this gives arr= [2,6,12,17]this is running sum 

# arr = [2, 4, 6, 5] 
# running_sum = []
# sum =0 
# for i in arr:
    
#     sum += i
#     running_sum.append(sum)


# print("original_arr:-", arr)
# print("running_sum:-",running_sum)

# array = [2,7,9,30]
# running_arr = []
# sum = 0
# for i in array:
#     sum += i
#     running_arr.append(sum)

# print("running_arr:-", running_arr)

# Day 9 of PLacement Training 
# SLIDING WINDOW :-COUNT THE VOVELS 

class Solution:
    def maxVowels(self, s, k):

        vowels = "aeiou"

        count = 0

        
        for i in range(k):
            if s[i] in vowels:
                count += 1

        max_count = count

        
        for i in range(k, len(s)):

            
            if s[i-k] in vowels:
                count -= 1

            
            if s[i] in vowels:
                count += 1

            max_count = max(max_count, count)

        return max_count


obj = Solution()

print(obj.maxVowels("thisismybook", 3))

# leetcode :- 643 Max avg subarray
# leetcode 88 :-  merge sorted array
# leetcode 167:- two sum 
# leetcode sliding window :- count the wovels 
# leetcode 1876 










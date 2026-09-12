# Traverse the array
arr = [10,20,30,40,50]
for i in range(len(arr)):

    print(arr [i])

# Insert element in an arry 
arr = [10, 20, 30, 40] # array me square brackets lagana hai 
arr.insert (1, 400)

print(arr)

# Delete element from arry
arr =[10, 20 ,30 , 50, 83]
arr.remove(30)
print(arr)

# remove by pop
arr = [10, 30 ,40, 60, 38]
arr.pop(1)
print(arr)

# Maximum and Minimum 
arr =[10, 30, 50, 60 ,70]
minimum = arr[0]
maximum = arr[0]

for num in arr:
    if num > maximum :
        maximum = num
    
    if num < minimum:
        minimum = num

print("Maximum" , maximum)
print("Minimum ", minimum)

# reverse an arry
arr =[20,30,40,50,60]
arr_reversed = arr[: : -1]

print(arr_reversed)

#  using slicing 
arr = [10,30,50,48,60]

start = 0
end = len(arr)-1
while start < end :
    arr[start],arr[end] = arr[end] ,arr[start]
    start += 1
    end -= 1
    print(arr)
    print("done ")

# Remove duplicate number 
arr =[1, 2, 4, 3,2, 5, 6, 4]
unique = []
for num in arr:
    if num  not in unique:

      unique.append(num)

print(unique)

#  string 
# TRAVERSAL OF STRING
s = "Bhawna"
for ch in s:
    print(ch)

# reverse of an string
s = "Bhawna"
reversed_s = s[: : -1]
print(reversed_s)

# without slicing
s = "Bhawna"
reversed_s = ""
for ch in s :
    reversed_s = ch + reversed_s

print (reversed_s)

# palindrome check
# madam , nitin --- this is a palindrom 

# with slicing
s = "madam"
if s == s[: : -1]:

  print("palindrome")

else:
  print("not palindrome")

#  without slicing 

s = "madam"
start = 0
end = len(s) - 1

flag = True
while start < end :
   if s[start]  != s[end]:
       flag = False
       break
   
start  += 1
end -= 1
if flag :
      print("palindrome")
else:
   print("not paalindrome")



   









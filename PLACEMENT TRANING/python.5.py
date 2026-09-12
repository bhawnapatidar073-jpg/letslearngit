# enqueue
# queue = []
# queue.append(10)
# queue.append(20)
# queue.append(30)
# print(queue)

# # dequeue
# queue = [10, 20, 30, 40 ,60]
# removed = queue.pop(0)
# print("removed", removed)
# print(queue)

# # queue using linked list 
# class Node:
#     def __init__(self , data):
#         self.data = data 
#         self.next = None 

    # def __init__(self)
    #     self.front = None 
    #     self.rear = None 

    # def enqueue(self, data):
    #     New_node = Node(data)

    #     if self.rear is None:
    #         self.front = self.rear = New_node
    #         return 
        
    #     self.rear.next = New_node
    #     self.rear = New_node

    # def dequeue(self):
    #     if self.front is None :
    #         print("the queue is empty.")

    #     removed = self.front.data
    #     self.front = self.front.next
        
    #     if self.front is None:
    #         self.rear  = None:

# searching :-
# linear search :- 
# def linear_search(arr, target):
#     for i in range(len(arr)):
#         if arr[i] == target:
#             return i
#     return -1


# arr = [10, 20, 30, 40, 50]

# print(linear_search(arr, 40))

# # binary search 
# def binary_search (arr, target):
# if mid == target :
#     return mid 
# elif mid > target:
#     right = mid 
# --
# elif [mid] < target:
#     left = mid 


# code for bubble sort 
# code for merge sort . 

# def merge_sort(arr):
#     if len(arr)<= 1 :
#         return arr 


#                code for the recursion 
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1 
    
#     return n * factorial(n - 1)
# num = 10
# print(factorial(num))


# fibonacci series 
def fibbonacci(n):
    # base case 
    if n == 0 :
        return 0 
    elif n == 1 :
        return 1 
    # recursive case 

    return fibbonacci(n-1) + fibbonacci(n-2)
# print the 10 digits 
for i in range(10):
    print(fibbonacci(i), end = "  ")

# 
    

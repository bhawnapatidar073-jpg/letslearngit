# calculator making 
# def calculator():
#      a= int(input("enter the first number:"))
#      b = int(input("enter the second number:"))
#      operator  = input(" enter your operator:")

# # for i  in range:
#      if operator == '+':
#             print(a + b) 
#      elif operator == '-':
#             print(a - b)
#      elif operator == '*':
#             print(a * b)
#      elif operator == '/':
#             print(a / b)
#             if ZeroDivisionError:
#                 print("it is not valid")
#      elif operator == '**':
#             print(a ** b)
                  
# x = calculator()

# print the table of 2 
# for i in range(1, 11):
#       print("2 * " ,i,  "=", 2*i)

# voting checker
# age = int(input("Enter your age: "))
 
# if  age >= 18:
#     print("you are eligible for vote :")
# else:
#     print("you are not eligible for vote , try next time:")

# s = "BhaAAwna"
# print(len(s))
# count = 0
# for ch in s:
#    if ch.isupper():
#     count += 1
# print(count)
# print("done")

# # print the vowel in the text :
# text = input("enter your text:")
# vowel = "aeiouAEIOU"
# for ch in text:
#     if ch in vowel:
#         print(ch)
# # 
# Make all letter of text in upper level

               # day 2 of training placements..


# import random 
# number = random.randint(1, 200)


# attempts = 0
# print("guess the number between 1 and 200")
# while True:
#     guess = int(input("Enter your guess: "))
#     attempts += 1

#     if guess < number:
#         print(" Too low! Try again.")
#     elif guess > number:
#         print(" Too high! Try again.")
#     else:
#         print(" Correct! You guessed it in", attempts, "attempts.")
#         break

# pattern questions 
# for i in range(5):
#     print("*", end = " ")

# for i in range(5):
#     for j in range(5):
#         print("*", end=" ")

#     print()
# triangle 
# for i in range(1,5):
#     for j in range(i):
#         print("*" , end= " ")

#     print()
# # Reverse triangle pattern


# for i in range(4 , 0 , -1):
#     for j in range(i):
#         print("*" , end= " ")

#     print()

# # mountain hill pattern
# n = 4

# for i in range(1, n+1):
#     for j in range(n-i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*" ,end="")
#     print()

# n= 4

# for i in range(1, n+1):
#     for j in range(n+i):
#         print(" ", end="")
#     for k in range(2*i-1):
#         print("*" ,end="")
#     print()
# n = 5 
# for i in range(1, n+1):
#     print(" "*(n-1) + "*" * (2*i-1))

#     for i in range(n-1, 0,-1):
#         print(" "*(n-1) + "*" * (2*i-1))

# FULL DIAMOND PATTERN
# n = 5
# for i in range(1, n+1):
#     print(" "*(n-i) + "*"*(2*i-1)) 
#     # it tells spaces are 4 when multiply (n-i) and * is 1 
#     # in "*"*(2*i-1)) ok it gives 1 star at ist row . 

# for i in range(n-1, 0, -1): #it means 5-1=4 spaces and 0 tak and -1
#     print(" "*(n-i) + "*"*(2*i-1))

# n = 5
# for i in range(1, n+1):
#     print("*"*i + " "*(2*(n-i)) + "*"*i)

# for i in range(n-1, 0, -1):
#     print("*"*i + " "*(2*(n-i)) + "*"*i)


# Full butterfly pattern by nested bloops 
# n = 5
# # 🔺 Upper Part
# for i in range(1, n+1):
#     # left stars
#     for j in range(i):
#         print("*", end="")

#     # spaces
#     for j in range(2*(n-i)):
#         print(" ", end="")

#     # right stars
#     for j in range(i):
#         print("*", end="")

#     print()

# #   Lower Part
# for i in range(n-1, 0, -1):
#     # left stars
#     for j in range(i):
#         print("*", end="")

#     # spaces
#     for j in range(2*(n-i)):
#         print(" ", end="")

#     # right stars
#     for j in range(i):
#         print("*", end="")

#     print()

    

# DAY THREE OF PLACEMENT TRAINING
# 
# Smart ATM simulator
# balance = 10000
# pin = 12345
 
# def check_balance():
#     print("check balane", balance)

# def deposit():
#     global balance
#     amount = float("Enter amount to deposit")
#     balance += amount
#     print("you have deposited successsfully: ")

# def withdrow():

#     global amount
#     amount = float("enter the amoount to withdrow :")
#     if amount > balance:
#         print("Insufficient balance")
#     else:
#         balance -= amount
#         print("plaese collect your cash")

# entered_pin = input("enter your pin :")
# if entered_pin == pin:
#     while True:
#         print("\n--- ATM Menu ---")
#         print("1. Check Balance")
#         print("2. Deposit")
#         print("3. Withdraw")
#         print("4. Change PIN")
#         print("5. Exit")

#         choice = input("Enter choice: ")

#         if choice == '1':
#             check_balance()
#         elif choice == '2':
#             deposit()
#         elif choice == '3':
#             withdraw()
#         elif choice == '4':
#             change_pin()
#         elif choice == '5':
#             print("Thank you for using ATM")
#             break
#         else:
#             print("Invalid choice")
#     else:

#      print("Wrong PIN")

# a  numbr after a double reversal

# class Solution(object):
#     def double_reversed (self, nums):
   
#      reversed_num = nums[::-1] 
#      double_reversed = reversed_num[::-1]

#      return double_reversed
    
    # Day 4 of placement training 
#  TOPIC : 1 .....check the number is even or odd:- 
# num = int(input("enter your number:"))

# if num % 2 == 0:
#     print("this is even number:")
# else:
#     print("this is odd number:")

# BY USING FUNCTON :
# def check():
#      num = int(input("Enter your number:"))
#      if num  == 0 :
#        print("it is even")
#      else:
#          print("it is odd")
        
#     print(check)
    


    











    

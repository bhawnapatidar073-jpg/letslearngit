# Day 2 of placement trainng 
# TOPIC : 1 .....check the number is even or odd:- 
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
# TOPIC 2 :-

# make a program to calculate tHe average sum of 1st n numbers :

# n = int(input("enter your number"))

# sum_n =  (n * (n+1)//2)
# average = sum_n / n

# print("sum_n =" , sum_n)
# print("average=", average)

# just calculate the factorial of n numbers 

# n = int(input("enter your number"))  
# fact = 1
# for i in range(1, n+1):
#       fact = fact * i 
# print("factorial  :" , fact )

# WAP TO REMOVE DUPLICATES FROM THE LIST :
# list = [1,3,4,5,2,6,8,4]
# unique_list = []
# for i in list :
#     if i  not in unique_list:
#         unique_list.append(i)
        
# print(unique_list)

# # print the list on ascending oreder
# reversed_list = unique_list[: : -1]
# print(reversed_list)

# list.sort()
# print(list)

# remove duplicates 
# list = [1 , 2, 2, 3, 4, 5, 4, 4]
# count = 0
# nl = []
# for i in list:
#     if i not in nl:
#         nl.append(i)
#     else:
#         count += 1 
        
# print("the new list is: ", nl)
# print("the counting of duplicate numbers is :",count)

# ................RPG GAME ................

# import random

# player = 100
# enemy = 100

# print("RPG Game Start!")

# while player > 0 and enemy > 0:
#     print("\nPlayer:", player, "Enemy:", enemy)

#     choice = input("1-Attack  2-Heal: ")

#     if choice == "1":
#         d = random.randint(10, 20)
#         enemy = enemy - d
#         print("You hit enemy for", d)

#     elif choice == "2":
#         h = random.randint(10, 20)
#         player = player + h
#         print("You heal", h)

#     else:
#         print("Wrong choice")
#         continue

#     if enemy > 0:
#         ed = random.randint(5, 15)
#         player = player - ed
#         print("Enemy hits you for", ed)

# if player > 0:
#     print("You Win!")
# else:
#     print("You Lose!")

# DAY 5  PLACEMENT TRAINING 
# MAKING A CLASS FIRST 
# class Student:
#     def __init__(self, name, age, location, hobbies):
#       self.name = name
#       self.age = age 
#       self.location = location
#       self.hobbies = hobbies 


#     def display(self): 
#       print("name :", self.name)
#       print("location :", self.location)
#       print("age :", self.age)
#       print("hobbies :", self.hobbies)


# s1 = Student( "Bhawna" ,"India", 20 , "Reading")
# s1.display()

# # another class of marks 
# class Marks():
#    def __init__(self ,English , Hindi , Maths):
#         self.English = English
#         self.Hindi = Hindi
#         self.Maths = Maths

#    def display(self):
#        print("English :", self.English)
#        print("Hindi:", self.Hindi)
#        print("Maths:", self.Maths)

# m1 = Marks(90, 80, 98)
# m1.display()

# # another class of account 
# class Account():
#    def __init__(self , display , deposite , withdraw):
#      self.display = display
#      self.deposite = deposite
#      self.withdraw = withdraw

#    def result(self):
#       print("display:", self.display)
#       print("deposite:",self.deposite)
#       print("withdraw:", self.withdraw)
    
# a1 = Account(1000, 200, 3000)

# a1.result()

# rought work 
# class Account():
#    def __init__(self , name , balance):
#      self.name = name
#      self._name = name # basically it makes the name private.
   
#      self.balance = balance

#    def getname(self):
#       return self.__name
   
   

     
#    def check(self):
#       print("name:", self.name)
#       print("balance:",self.balance)

#    def deposite(self, amount):
#       self.balance += amount 
#       print("deposited", amount)
     
#    def withdrow(self , amount):
#       if amount > self.balance:
#          print("Not enoungh balance")
#       else:
#            self.balance -= amount
#            print("withdrow_amount" , amount)
           
# a1 = Account("Bhawna", 1000)

# print("name:", a1.get_name())

# a1.check()
# a1.deposite(200)
# a1.withdrow(300)
# a1.check()
# print(a1._name)         # this is used to call for private.


# encapsulation

# NEW CODE
# class Account:
#     def __init__(self, name, balance):
#         self.__name = name      # private variable
#         self.balance = balance

#     # Getter
#     def get_name(self):
#         return self.__name

    # Setter
    def set_name(self, name):
        self.__name = name

    def check(self):
        print("Name:", self.__name)
        print("Balance:", self.balance)

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)


object
a1 = Account("Bhawna", 1000)

print("Name:", a1.get_name()) # get is used to read or access the private variable.
 
a1.set_name("riya") # to print the set and set is used to update the name

a1.check()
a1.deposit(200)
# a1.withdraw(300)
# a1.check()


#/hod behaves differently in different methods .
class Vehicle():
    def start(self):
        print("Vehicle is started:")

class Bike():
    def start(self):
        print("Bikes start with the Kick: ")

class car():
    def start(self):
        print("car start with the key:" )

# object making
v1 = car()
v2 = Bike()

v1.start()
v2.start()

# POLYMORPHISM ANOTHER EXAMPLE  
class person():
    def react(self):
        print("how he reacts:")

class man():
    def react(self):
        print("he react very loud:")

class women():
    def react(self):
        print("he react very normal:")

c1 = man()
c2 = women()

c1.react()
c2.react()












        

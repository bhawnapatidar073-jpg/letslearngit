# class Account:
#     def __init__(self, name, balance):
#         self.name = name
#         self.balance = balance

#     def display(self):
#         print("Name:", self.name)
#         print("Balance:", self.balance)

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Not enough balance!")
#         else:
#             self.balance -= amount
#             print("Withdrawn:", amount)


# # create account
# acc1 = Account("Bhawna", 1000)

# # use methods
# acc1.display()
# acc1.deposit(500)
# acc1.withdraw(300)
# acc1.display()

# palindorme check : - here i use the loop to make a palindrome .
# s = input("enter your letter:")
# rev = ""  # ye ek reverse naam se ek store karne ke liye banaya hai .
# for i in s:
#     rev = i + rev
    
# if s == rev:
#     print("It is palindrome:")
# else:
#     print("it is not palindrome;")

# count vowels
# s = input("enter your letter:")
# vowel = ['a', 'i','e','o','u']

# count = 0
# for i in s:
#     if i.lower() in vowel:
#        count += 1

# print(count)

from abc import ABC, abstractmethod

#  Product Class 
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

#  Shopping Cart (Composition) 
class ShoppingCart:
    def __init__(self):
        self.products = []   # contains Product objects

    def add_product(self, product):
        self.products.append(product)

    def get_total(self):
        total = 0
        for p in self.products:
            total += p.price
        return total

# Coupon 
class Coupon:
    def __init__(self, code, discount_percent):
        self.code = code
        self.discount_percent = discount_percent

    def apply_discount(self, amount):
        return amount - (amount * self.discount_percent / 100)

# Payment (Polymorphism)
class PaymentProcessor(ABC):

    @abstractmethod
    def process_payment(self, amount):
        pass


class CreditCardPayment(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Paid ₹{amount} using Credit Card")


class PayPalPayment(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Paid ₹{amount} using PayPal")


class CryptoPayment(PaymentProcessor):
    def process_payment(self, amount):
        print(f"Paid ₹{amount} using Crypto")

# Order Class 
class Order:
    def __init__(self, cart, payment_method):
        self.cart = cart
        self.payment_method = payment_method

    def place_order(self, coupon=None):
        total = self.cart.get_total()

        if coupon:
            total = coupon.apply_discount(total)
            print("Coupon Applied!")

        print("Final Amount:", total)

        # Polymorphism here
        self.payment_method.process_payment(total)


# MAIN 
p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)

cart = ShoppingCart()
cart.add_product(p1)
cart.add_product(p2)

coupon = Coupon("SAVE10", 10)

payment = CreditCardPayment()   # try PayPalPayment() or CryptoPayment()

order = Order(cart, payment)
order.place_order(coupon)



class Solution:
    def maxVowels(self, s, k):

        vowels = "aeiou"

        count = 0

        # First window
        for i in range(k):
            if s[i] in vowels:
                count += 1

        max_count = count

        # Sliding window
        for i in range(k, len(s)):

            # remove left character
            if s[i-k] in vowels:
                count -= 1

            # add right character
            if s[i] in vowels:
                count += 1

            max_count = max(max_count, count)

        return max_count


obj = Solution()

print(obj.maxVowels("abciiidef", 3))

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_beginning(self, data):
        new_node = Node(data)     # Step 1
        new_node.next = self.head # Step 2
        self.head = new_node      # Step 3

    # Display Linked List
    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# Driver Code
ll = LinkedList()

ll.insert_beginning(30)
ll.insert_beginning(20)
ll.insert_beginning(10)

ll.display()
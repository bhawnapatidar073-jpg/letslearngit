# Multi-Tiered "E-Commerce" Backend
# Simulate the logic behind a site like Amazon.
#     --> Classes: Product, ShoppingCart, Order, and PaymentProcessor.
#     --> Polymorphism: Different payment methods (CreditCard, PayPal, Crypto). All have a process_payment() method, but the internal logic for each is totally different.
#     --> Composition: A ShoppingCart isn't a Product, but it contains a list of Product objects.
#     --> Logic: A discount engine that applies Coupon objects to the total price.

# Project
class Product():
    def __init__(self, name ,type, ):
        self.name = name 
        self.type = type
       

    def show(self):
        print("name:" , self.name)
        print("type:" , self.type)
       

class Shoppingcard():
  def __init__(self):
        self.product = []

  def add_product(self):
        self.product.append(product)

  def getTotal(self):
      total = 0
      for p in self.product:
          Total  += p.price

      return Total 
  

class Order():
  def request(self ,price ):
      self.price = price

  def  show(self):
      
      print("price", self.price)

p1 = Product("Laptop", 50000)
p2 = Product("Mouse", 500)

cart = ShoppingCart()

cart.add_product(p1)
cart.add_product(p2)

coupon = Coupon("SAVE10", 10)

payment = CreditCardPayment()   # try PayPalPayment() or CryptoPayment()

order = Order(cart, payment)
order.place_order(coupon)


 


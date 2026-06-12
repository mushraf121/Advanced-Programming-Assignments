# ==========================================
# E-Commerce Order Processing System
from abc import ABC, abstractmethod

# ==========================================
# ORDER MODULE
# ==========================================

class Order(ABC):

def __init__(self, order_id, amount):
self.order_id = order_id
self.amount = amount

@abstractmethod
def calculate_final_amount(self):
pass

# Regular Order
class RegularOrder(Order):

def calculate_final_amount(self):

return self.amount

# Discounted Order
class DiscountedOrder(Order):

def calculate_final_amount(self):

# 10% discount
return self.amount - (self.amount * 0.10)

# Priority Order
class PriorityOrder(Order):

def calculate_final_amount(self):

# Extra priority charge
return self.amount + 100

# ==========================================
# PAYMENT MODULE
# ==========================================

class PaymentMethod(ABC):

@abstractmethod
def pay(self, amount):
pass

# Credit Card Payment
class CreditCardPayment(PaymentMethod):

def pay(self, amount):

print("\n[PAYMENT]")
print(f"Payment of Rs.{amount} done using Credit Card")

# UPI Payment
class UPIPayment(PaymentMethod):

def pay(self, amount):

print("\n[PAYMENT]")
print(f"Payment of Rs.{amount} done using UPI")

# Wallet Payment
class WalletPayment(PaymentMethod):

def pay(self, amount):

print("\n[PAYMENT]")
print(f"Payment of Rs.{amount} done using Wallet")

# ==========================================
# NOTIFICATION MODULE

# ==========================================

class NotificationService(ABC):

@abstractmethod
def send_notification(self, message):
pass

# Email Notification
class EmailNotification(NotificationService):

def send_notification(self, message):

print("\n[EMAIL NOTIFICATION]")
print(message)

# SMS Notification
class SMSNotification(NotificationService):

def send_notification(self, message):

print("\n[SMS NOTIFICATION]")
print(message)

# Push Notification
class PushNotification(NotificationService):

def send_notification(self, message):

print("\n[PUSH NOTIFICATION]")
print(message)

# ==========================================
# STORAGE MODULE
# ==========================================

class OrderRepository(ABC):

@abstractmethod
def save_order(self, order):
pass

# Database Storage
class DatabaseRepository(OrderRepository):

def save_order(self, order):

print("\n[DATABASE STORAGE]")
print(f"Order {order.order_id} saved in Database")

# File Storage
class FileRepository(OrderRepository):

def save_order(self, order):

print("\n[FILE STORAGE]")
print(f"Order {order.order_id} saved in File")

# ==========================================
# ORDER SERVICE
# ==========================================

class OrderService:

def __init__(self,
payment_method,
notification_service,
repository):

self.payment_method = payment_method
self.notification_service = notification_service
self.repository = repository

def place_order(self, order):

print("\n===================================")
print("ORDER PROCESSING STARTED")
print("===================================")

print(f"\nOrder ID : {order.order_id}")
print(f"Original Amount : Rs.{order.amount}")

# Calculate final amount
final_amount = order.calculate_final_amount()

print(f"Final Amount : Rs.{final_amount}")

# Process payment
self.payment_method.pay(final_amount)

# Save order
self.repository.save_order(order)

# Send notification
self.notification_service.send_notification(
f"Order {order.order_id} placed successfully!"
)

print("\n===================================")
print("ORDER PROCESSING COMPLETED")
print("===================================")

# ==========================================
# MAIN PROGRAM
# ==========================================

# Create Order
order = DiscountedOrder("ORD101", 5000)

# Select Payment Method
payment_method = UPIPayment()

# Select Notification Method
notification_service = EmailNotification()

# Select Storage Method
repository = DatabaseRepository()

# Create Order Service
order_service = OrderService(
payment_method,
notification_service,
repository
)

# Place Order
order_service.place_order(order)
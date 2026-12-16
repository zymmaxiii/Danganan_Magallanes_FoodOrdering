# Danganan, Zyrene Sophia Mendoza
# Magallanes, Marc Aeron Atienza
# GRADE 9 - ARGON
# CS3 Q2 PRACTICAL EXAM (AA2)

from abc import ABC, abstractmethod

class Payment:

  def __init__(self, customer_name, food_item, unit_price, quantity):
    self.__customer_name = customer_name
    self.__food_item = food_item
    self.__quantity = quantity
    self.__unit_price = unit_price

  def get_customer_name(self):
    return self.__customer_name

  def get_food_item(self):
    return self.__food_item

  def get_quantity(self):
    return self.__quantity

  def get_unit_price(self):
    return self.__unit_price

  def get_total_amount(self):
    return self.get_quantity() * self.get_unit_price()

  def display_order(self):
    print(f"""
    Customer: {self.get_customer_name()}
    Food Item: {self.get_food_item()}
    Quantity: {self.get_quantity()}
    Unit Price: PHP {self.get_unit_price()}
    Total Amount: {self.get_total_amount()}
    """)

  @abstractmethod
  def process_payment(self):
    pass

class CashPayment(Payment):
    def __init__(self, customer_name, food_item, unit_price, quantity, cash_received):
        super().__init__(customer_name, food_item, unit_price, quantity)
        self.cash_received = cash_received

    def process_payment(self):
      print("Payment Method: Cash")
      if self.cash_received == self.get_total_amount():
        print(f"Payment Details: Paid PHP {self.cash_received} (exact amount).")
      else:
        change = self.cash_received - self.get_total_amount()
        print(f"Payment Details: Paid PHP {self.cash_received}.")
        print(f"Change is PHP {change}.")
      print("Payment Successful!")

class GCashPayment(Payment):
  def __init__(self, customer_name, food_item, unit_price, quantity, reference_number):
    super().__init__(customer_name, food_item, unit_price, quantity)
    self.__reference_number = reference_number

  def get_reference_number(self):
    return self.__reference_number

  def process_payment(self):
    total = self.get_total_amount()
    print("Payment Method: GCash")
    print(f"Payment Details: Reference No. - {self.__reference_number}")
    print("Payment successful!")

class CardPayment(Payment):
  def __init__(self, customer_name, food_item, unit_price, quantity, card_type):
    super().__init__(customer_name, food_item, unit_price, quantity)
    self.__card_type = card_type

  def get_card_type(self):
    return self.__card_type

  def process_payment(self):
    print("Payment Method: Card")
    print(f"Payment Details: Type - {self.__card_type}")
    print("Payment successful!")

MENU = {
    1: ("Chicken Burger", 120),
    2: ("Pepperoni Pizza", 250),
    3: ("Carbonara", 180),
}

def display_menu():
  print("======================================")
  print("     FOOD ORDERING PAYMENT SYSTEM")
  print("======================================")
  print("\n========= FOOD MENU ===========")
  for num, (item, price) in MENU.items():
    print(f"{num}. {item} - PHP {price}")
  print("===============================")
display_menu()

methods = [CashPayment, GCashPayment, CardPayment]
for i in methods:
  if i == CashPayment:
    print("\n--- CASH ORDER ---")
    def get_order_details():
      customer_name = input("Enter customer name: ")
      choice = int(input("Select food item (1-3): "))
      food_item, unit_price = MENU[choice]
      quantity = int(input("Enter quantity: "))
      cash_received = int(input("Enter cash received: "))
      return customer_name, food_item, unit_price, quantity, cash_received
    customer_name, food_item, unit_price, quantity, cash_received = get_order_details()
    order_Cash = CashPayment(customer_name, food_item, unit_price, quantity, cash_received)
  elif i == GCashPayment:
    print("\n--- GCASH ORDER --- ")
    def get_order_details():
      customer_name = input("Enter customer name: ")
      choice = int(input("Select food item (1-3): "))
      food_item, unit_price = MENU[choice]
      quantity = int(input("Enter quantity: "))
      reference_number = input("Enter GCash reference number: ")
      return customer_name, food_item, unit_price, quantity, reference_number
    customer_name, food_item, unit_price, quantity, reference_number = get_order_details()
    order_GCash = GCashPayment(customer_name, food_item, unit_price, quantity, reference_number)
  else:
    print("\n--- CARD ORDER --- ")
    def get_order_details():
      customer_name = input("Enter customer name: ")
      choice = int(input("Select food item (1-3): "))
      food_item, unit_price = MENU[choice]
      quantity = int(input("Enter quantity: "))
      card_type = input("Enter card type (Visa/MasterCard): ")
      return customer_name, food_item, unit_price, quantity, card_type
    customer_name, food_item, unit_price, quantity, card_type = get_order_details()
    order_Card = CardPayment(customer_name, food_item, unit_price, quantity, card_type)

print("\n===============================")
print("        ORDER SUMMARY          ")
print("===============================")
order_Cash.display_order()
order_Cash.process_payment()
print("\n-------------------------------")
order_GCash.display_order()
order_GCash.process_payment()
print("\n-------------------------------")
order_Card.display_order()
order_Card.process_payment()
print("\n===============================")
print("        END OF PROGRAM         ")
print("===============================")

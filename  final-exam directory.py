class Person:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        for i in range(3):
            print(f"Hi, I'm {self.name[i]}.")

class Customer:

    def __init__(self, name):
        super().__init__(name)
        self._items = []

    def place_order(self, item):
        item = DeliveryOrder(self, item)
        self._items.append(item)
        return item

class Driver:

    def __init__(self, name, vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def Method_deliver(self):
        for i in range (2):
            print(f" {self.name[-1]} is delivering {item} to {self.name[i]} using {self.vehicle}.")

class DeliveryOrder:

    def __init__(self, customer, item, status = ""):
        self.customer = customer
        self.item = item
        self.status = status

    def assign_driver(self):
        for i in range (2):
            print("Order Summary:")
            print(f"Item: {item[i]}")
            print(f"Customer: {name[i]}")
            print(f"Status: {status[-2]}")
            print(f"Driver: {name[-1]}")

    def summary(self):
        return
    

name = ["Alice", "Bob", "David"]
item = ["Laptop", "Headphones"]
status = ["preparing","delivered"]
vehicle = ["motorcycle"]

p = Person(name)
c = Customer(name)
d = Driver()
do = DeliveryOrder()

p.introduce()
d.Method_deliver()


        

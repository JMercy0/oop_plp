# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, battery):
        super().__init__(brand, model)   # call parent constructor
        self.__battery = battery         # private attribute (encapsulation)

    def charge(self, amount):
        self.__battery += amount
        if self.__battery > 100:
            self.__battery = 100

    def use(self, hours):
        self.__battery -= hours * 10
        if self.__battery < 0:
            self.__battery = 0

    def get_battery(self):
        return f"Battery: {self.__battery}%"

# Usage
phone1 = Smartphone("Apple", "iPhone 15", 80)
print(phone1.device_info())  # from parent class
phone1.use(3)
print(phone1.get_battery())
phone1.charge(50)
print(phone1.get_battery())

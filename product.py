#Manages a single product

from inventory_item import InventoryItem

class Product(InventoryItem):

    #constructor
    def __init__(self,product_id,name,category,quantity,price,reorder_level):
        #private variables
        self.__product_id=product_id
        self.__name=name
        self.__category=category

        #to avoid negative values
        self.set_quantity(quantity)  
        self.set_price(price)
        self.set_reorder_level(reorder_level)

    #getter and setter for product_id
    def get_product_id(self):
        return self.__product_id

    def set_product_id(self,product_id):
        self.__product_id=product_id

    #getter and setter for name
    def get_name(self):
        return self.__name

    def set_name(self,name):
        self.__name=name

    #getter and setter for category
    def get_category(self):
        return self.__category

    def set_category(self,category):
        self.__category=category

    #getter and setter for quantity
    def get_quantity(self):
        return self.__quantity

    def set_quantity(self,quantity):
        if isinstance(quantity,int) and not isinstance(quantity,bool) and quantity>=0:
            self.__quantity=quantity
        else:
            raise ValueError("Quantity cannot be negative.")

    #getter and setter for price
    def get_price(self):
        return self.__price

    def set_price(self,price):
        if isinstance(price,(int,float)) and not isinstance(price,bool) and price>=0:
            self.__price=price
        else:
            raise ValueError("Price cannot be negative.")

    #getter and setter for reorder_level
    def get_reorder_level(self):
        return self.__reorder_level

    def set_reorder_level(self,reorder_level):
        if isinstance(reorder_level,int) and not isinstance(reorder_level,bool) and reorder_level>=0:
            self.__reorder_level=reorder_level
        else:
            raise ValueError("Reorder Value cannot be negative.")
        

    def display_details(self):
        print(f"Product_id:{self.get_product_id()}")
        print(f"Product_Name:{self.get_name()}")
        print(f"Category:{self.get_category()}")
        print(f"Quantity:{self.get_quantity()}")
        print(f"Price:{self.get_price()}")
        print(f"Reorder_Level:{self.get_reorder_level()}")


    def calculate_value(self):
        return self.get_quantity()*self.get_price()

        
        
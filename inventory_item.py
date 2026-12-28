from abc import ABC,abstractmethod

#defines an abstract class
class InventoryItem(ABC): 

    @abstractmethod #decorater to define abstract class
    def display_details(self):
        pass #placeholder(No implementation yet)

    @abstractmethod
    def calculate_value(self):
        pass

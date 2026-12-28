#Handling all the operations related to product
#Manages multiple products at a time.

from product import Product

class Inventory:

    def __init__(self):
        self.products=[]

    #to add product in inventory
    def add_product(self,product):
        product_id=product.get_product_id()
        for i in self.products:
            if i.get_product_id()==product_id:
                print("Product already exists!!")
                return
            
        self.products.append(product)
        print("Product added successfully!!")

    #to display all the products
    def view_products(self):
        if not self.products:
            print("No products available!!")
            return
        else:
            for i in self.products:
                i.display_details()

    #to search a product
    def search_product(self,product_id):
        for i in self.products:
            if i.get_product_id()==product_id:
                return i
        return None

    #to delete a product
    def delete_product(self,product_id):
        product=self.search_product(product_id)
        if product is not None:
            self.products.remove(product)
            print("Successfully deleted!!")
        else:
            print("Product not found!!")

    #to update a product
    def update_product(self,product_id):
        product=self.search_product(product_id)
        if product is not None:
            name=input("Enter product name:")
            product.set_name(name)

            try:
                quantity=int(input("Enter the quantity of product:"))
                product.set_quantity(quantity)
            except ValueError as e:
                print("Invalid quantity:",e)

        else:
            print("Product not found!!")
            return

    #update stock
    def update_stock(self,product_id):
        product=self.search_product(product_id)

        if product is not None:
            print('''
1.Increase the stock
2.Decrease the stock
            ''')
            try:
                ch=int(input("Enter your choice:"))
                av_stock=product.get_quantity()
                if ch==1:
                    inc_stock=int(input("Enter amount of new stock:"))
                    
                    if inc_stock<=0:
                        print("Stock amount must be positive!!")
                    else:
                        product.set_quantity(av_stock+inc_stock)
                        print("Stock increased successfully!!")
                elif ch==2:
                    dec_stock=int(input("Enter amount of stock to remove:"))
                    
                    if dec_stock<=0:
                        print("Stock amount must be positive!!")
                    elif dec_stock>av_stock:
                        print("Insufficient stock!!")
                    else:
                        product.set_quantity(av_stock-dec_stock)
                        print("Stock decreased successfully!!")
                else:
                    print("Invalid Input!!")

            except ValueError as e:
                print("Invalid input:",e)

        else:
            print("Product not Found!!")


    #low stock alert
    def low_stock_alert(self):
        found=False
        if self.products:
            for i in self.products:
                quantity=i.get_quantity()
                reorder_level=i.get_reorder_level()
                if quantity<=reorder_level:
                    found=True
                    print("Product needs Restocking!!")
                    print("**Details of Product**")
                    i.display_details()
            
            if not found:
                print("All the products have enough stock.")
        else:
            print("No products are available.")

    #generate inventory report()
    def generate_report(self):
        if not self.products:
            print("Inventory is empty!!")
            return
       
        total_stock=len(self.products)
        total_quantity=0
        total_value=0

        for i in self.products:
            quantity=i.get_quantity()
            total_quantity+=quantity

            value=i.calculate_value()
            total_value+=value

        print("Total products in inventory:",total_stock)
        print("Total quantity in inventory:",total_quantity)
        print("Total value of products in inventory:",total_value)
                    

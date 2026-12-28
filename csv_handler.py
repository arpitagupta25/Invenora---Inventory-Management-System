#Handles all the csv file operations
from product import Product
import csv

class CSVHandler:
    def __init__(self,fileName):
        self.filename=fileName

    #for writing ojects inside the file
    def save_products(self,products):
        with open(self.filename,"w",newline="") as f:
            fieldname=["Product ID","Product Name","Category","Quantity","Price","Reorder Level"]
            writer=csv.DictWriter(f,fieldnames=fieldname)
            writer.writeheader() #automatically understands the header as attribute provided under fieldnames
            for i in products:
                product_id=i.get_product_id()
                name=i.get_name()
                category=i.get_category()
                quantity=int(i.get_quantity())
                price=float(i.get_price())
                reorder_level=int(i.get_reorder_level())
                row={"Product ID":product_id,
                     "Product Name":name,
                     "Category":category,
                     "Quantity":quantity,
                     "Price":price,
                     "Reorder Level":reorder_level
                    }
                writer.writerow(row)

    #for reading objects inside the file
    def load_products(self):
        products=[]
        try:
            with open(self.filename,"r",newline="") as f:
                reader=csv.DictReader(f)
                for row in reader:
                    product_id=int(row["Product ID"])
                    name=row["Product Name"]
                    category=row["Category"]
                    quantity=int(row["Quantity"])
                    price=float(row["Price"])
                    reorder_level=int(row["Reorder Level"])
                    p=Product(product_id,name,category,quantity,price,reorder_level)
                    products.append(p)
            if not products:
                return []
            return products
        except FileNotFoundError as fe:
            print(f"File doesn't Exist:{fe}")
            return []


                
                                
                    




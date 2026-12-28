from inventory import Inventory
from csv_handler import CSVHandler
from product import Product

inv=Inventory()
csv_handler=CSVHandler("product.csv")
inv.products=csv_handler.load_products()

#main function
if __name__=="__main__":
    while True:
        try:
            print('''
***INVENORA***

1. Add Product
2. View Product
3. Search Product
4. Delete Product
5. Update Product
6. Update Stock
7. Low Stock Alert
8. Generate Inventory Report
9. Exit
''')
            ch=int(input("Enter your choice:"))
            if ch==1:
                print("***TO ADD a PRODUCT***\n")
                product_id=int(input("Enter the product ID:"))

                # Check whether Product ID already exists
                if inv.search_product(product_id) is not None:
                    print("Product already exists!!")
                else:
                    name=input("Enter product name:")
                    category=input("Enter the products's category:")
                    quantity=int(input("Enter the quantity:"))
                    price=float(input("Enter the price:"))
                    reorder_level=int(input("Enter the reorder level:"))

                    p=Product(product_id,name,category,quantity,price,reorder_level)
                    inv.add_product(p)
            elif ch==2:
                print("***AVAILABLE PRODUCT***\n")
                inv.view_products()
            elif ch==3:
                print("***TO SEARCH a PRODUCT***\n")
                product_id=int(input("Enter the product ID to search:"))
                product=inv.search_product(product_id)
                if product is not None:
                    product.display_details()
                else:
                    print("Product not found!!")
            elif ch==4:
                print("***TO DELETE a PRODUCT***\n")
                product_id=int(input("Enter the product ID to delete:"))
                inv.delete_product(product_id)
            elif ch==5:
                print("***TO UPDATE a PRODUCT***\n")
                product_id=int(input("Enter the product ID to update:"))
                inv.update_product(product_id)
            elif ch==6:
                print("***TO UPDATE a STOCK***\n")
                product_id=int(input("Enter the product ID to update the stock:"))
                inv.update_stock(product_id)
            elif ch==7:
                print("***LOW STOCK ALERT***\n")
                inv.low_stock_alert()
            elif ch==8:
                print("***INVENTORY REPORT***\n")
                inv.generate_report()
            elif ch==9:
                csv_handler.save_products(inv.products)
                print("Inventory saved successfully!")
                print("Thank you for using Inventory Management System!")
                break
            else:
                print("Invalid choice!!")
                print("Try Again!!")

        except ValueError as e:
            print("Invalid Input:",e)


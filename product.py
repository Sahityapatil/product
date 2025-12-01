def product_details(id,name,quantity,price):
    result =(
            f"Product ID:{id}\n"
            f"Product Name:{name}\n"
            f"Quantity:{quantity}\n"
            f"Price:{price}\n"
            )
    return result
if __name__ == "__main__":
    id="L1001"
    name="Laptop"
    quantity=2
    price=75000
    print(product_details(id,name,quantity,price))
    
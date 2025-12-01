from product import product_details
def test_product_details():
    expected_output=(
        "Product ID:L1001\n"
        "Product Name:Laptop\n"
        "Quantity:2\n"
        "Price:75000\n"
    )
    assert product_details("L1001", "Laptop", 2, 75000) == expected_output
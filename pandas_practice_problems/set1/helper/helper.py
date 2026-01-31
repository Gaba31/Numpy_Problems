from datetime import date
from faker import Faker
import pandas as pd


def e_commerce_sales()-> pd.DataFrame:
    fk = Faker()
    order_id_list = [i for i in range(1,501)]
    order_date_list = fk.date_between(
        start_date = date(2025,1,1),
        end_date = date(2026,1,1)
    )
    customer_id_list = [i for i in range(1,501)]
    product_category_list = [
        "Smartphone",
        "Air Fryer",
        "Women’s Jeans",
        "Conditioner",
        "Desk Organizer",
        "Rice",
        "Pasta",
        "Yoga Mat",
        "Video Game"
    ]
    min_price = 100
    max_price = 1000

    min_quantity = 1
    max_quantity = 10

    min_discount = 5
    max_discount = 40

    order_id = []
    order_date  = []
    customer_id = []
    product_category = []
    price_of_product = []
    quantity = []
    discount_percent = []

    data = {
        "order_id" : order_id,
        "order_date" : order_date,
        "customer_id" : customer_id,
        "product_category" : product_category,
        "price_of_product" : price_of_product,
        "quantity" : quantity,
        "discount_percent" : discount_percent
    }

    for _ in range(500):
        order_id.append(fk.random_element(order_id_list))
        order_date.append(fk.date_between_dates(order_date_list))
        customer_id.append(fk.random_element(customer_id_list))
        product_category.append(fk.random_element(product_category_list))
        price_of_product.append(fk.random_int(min_price,max_price))
        quantity.append(fk.random_int(min_quantity,max_quantity))
        discount_percent.append(fk.random_int(min_discount,max_discount))

    return pd.DataFrame(data)


if __name__ == "__main__":
    print(e_commerce_sales())
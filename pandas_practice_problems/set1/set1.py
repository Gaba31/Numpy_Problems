import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from helper.helper import e_commerce_sales


def price_after_discount(df):
    total_amount = df["quantity"] * df["price_of_product"]
    discount_price = (df["discount_percent"]/100) * total_amount
    df["price_after_discount"] = total_amount - discount_price
    print(f"Adding Final price after discount column in data : \n")
    return df

def monthly_revenue_per_product(df):
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["month"] = df["order_date"].dt.to_period("M")
    

def main():
    df = e_commerce_sales()
    df = price_after_discount(df)
    df = monthly_revenue_per_product(df)
    print(df)


if __name__ == "__main__":
    main()

# Set 1 (Retail Analytics)
# NumPy (Intermediate)
#  A retail company records daily sales of 5 products across 30 days in a 2D NumPy array of shape (30, 5).
#  Due to a system error, negative values appear in the dataset.
# Task:
# Replace negative values with 0
#
# Compute the average weekly sales per product (assume 7 days = 1 week)
#
# Identify the product with the highest average weekly sales

import numpy as np


def main():
    arr = np.random.randint(-20,150,(30,5))
    # print(arr)
    #Replace negative values with 0
    arr = np.where(arr<0,0,arr)
    # print(arr)
    #Compute the average weekly sales per product (assume 7 days = 1 week)
    arr_28 = arr[:28]
    weekly_sales = arr_28.reshape(4,7,5).sum(axis=1)
    avg_weekly_sales = weekly_sales.mean(axis=0)
    print(avg_weekly_sales)
    #Identify the product with the highest average weekly sales
    print(np.argmax(avg_weekly_sales)+1)


if __name__ == "__main__":
    main()
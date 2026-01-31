# Set 2 (Employee Performance System)
# NumPy (Intermediate)
#  An HR system stores employee performance ratings (scale 1–5) for 100 employees over 4 quarters in a NumPy array.
# Task:
# Normalize the ratings using min-max normalization
# Calculate the average rating per employee
# Identify employees whose average rating is above the company mean

import numpy as np

def normalize_the_rating(emp_performance):
    min_rating = emp_performance.min()
    max_rating = emp_performance.max()
    normalized = (emp_performance - min_rating) / (max_rating - min_rating)
    return normalized

def avg_rating(emp_performance):
    avg_rating_per_emp = np.mean(emp_performance, axis=1)
    return avg_rating_per_emp

def avg_rating_abv_company(avg_rating_per_emp):
    company_mean = avg_rating_per_emp.mean()
    above_mean_employees = np.where(avg_rating_per_emp > company_mean)[0]
    return above_mean_employees

def main():
    emp_performance = np.random.randint(1, 6, (100, 4))

    normalized = normalize_the_rating(emp_performance)
    avg_rating_per_employee = avg_rating(emp_performance)
    above_mean_employees = avg_rating_abv_company(avg_rating_per_employee)

    print("Normalized Data:\n", normalized)
    print("\nAvg rating per employee:\n", avg_rating_per_employee)
    print("\nEmployees above company mean (index):\n", above_mean_employees)

if __name__ == "__main__":
    main()

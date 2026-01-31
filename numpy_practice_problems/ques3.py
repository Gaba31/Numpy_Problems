# Set 3 (Weather Monitoring System)
# NumPy (Intermediate)
#  A weather station stores hourly temperature readings for 7 days in a NumPy array of shape (7, 24).
# Task:
# Find the daily maximum and minimum temperature
# Identify the day with the largest temperature variation
# Replace outliers beyond ±2 standard deviations with the mean temperature

import numpy as np

def daily_max_and_min(temperature_readings):
    #Find the daily maximum and minimum temperature
    daily_max = np.max(temperature_readings,axis = 0)
    daily_min = np.min(temperature_readings,axis = 0)
    return daily_max , daily_min

def largest_variation(temperature_readings):
    daily_max , daily_min = daily_max_and_min(temperature_readings)

    daily_variation = daily_max - daily_min

    day_with_max_variation = np.argmax(daily_variation,axis = 1)
    return day_with_max_variation

def main():
    temperature_readings = np.random.randint(-20,50,(7,24))
    print(temperature_readings)
    daily_max , daily_min = daily_max_and_min(temperature_readings)
    # Identify the day with largest variation
    day_with_max_variation = largest_variation(temperature_readings)

if __name__ == "__main__":
    main()
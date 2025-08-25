import numpy as np

temperatures = np.array([20, 15, 18, 21, 24, 16, 25])
print(f"Temperatures: {temperatures}")

mean_temperature = np.mean(temperatures)
max_temperature = np.max(temperatures)
min_temperature = np.min(temperatures)

print(f"Average Temperature = {mean_temperature}")
print(f"Highest Temperature = {max_temperature}")
print(f"Lowest Temperature = {min_temperature}")

for i in range(7):
    usertemperatures = int(input(f"Enter the {i + 1} Temperature: "))
    temperatures[[i]] = [usertemperatures]

mean_temperature = np.mean(temperatures)
max_temperature = np.max(temperatures)
min_temperature = np.min(temperatures)

print(f"Average Temperature = {mean_temperature}")
print(f"Highest Temperature = {max_temperature}")
print(f"Lowest Temperature = {min_temperature}")
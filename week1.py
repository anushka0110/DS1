
import csv     # imports the csv module
import sys      # imports the sys module

f = open('TB_burden_countries_2014-09-29.csv') # opens the csv file
for row in csv.reader(f):
    print(row)
    
#PART-1

# Initialize counters and totals
total_rows = 0
sum_all = 0
count_all = 0

sum_1990 = 0
count_1990 = 0

sum_2011 = 0
count_2011 = 0

# Open the CSV file
with open('TB_burden_countries_2014-09-29.csv', 'r') as file:
    reader = csv.reader(file)
    
    header = next(reader) 
    
   
    year_index = header.index("year")
    value_index = header.index("e_prev_num_lo")
    
    for row in reader:
        total_rows += 1

        try:
            year = int(row[year_index])
            value = float(row[value_index].strip())  
    
            sum_all += value
            count_all += 1

            if year == 1990:
                sum_1990 += value
                count_1990 += 1

            elif year == 2011:
                sum_2011 += value
                count_2011 += 1

        except (ValueError, IndexError):
            continue


average_all = sum_all / count_all if count_all else 0
average_1990 = sum_1990 / count_1990 if count_1990 else 0
average_2011 = sum_2011 / count_2011 if count_2011 else 0

#1
print(total_rows)

#2
print(round(average_all, 2))

#3
print(round(average_1990, 2))
print(round(average_2011, 2))

#PART-2

import numpy as np

#1
array_1 = np.arange(5,16)
print(array_1)

#2
array_2 = np.linspace(0,23,7)
print(array_2)

#3
array_3 = np.random.uniform(low=-1.0, high=1.0, size= 1000)
print(array_3[:10])

#4
import matplotlib.pyplot as plt
plt.hist(array_3, bins=30, edgecolor='black')
plt.title('Histogram of Uniform Distribution (-1 to 1)')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.grid(True)
plt.show()

#5
x = np.random.rand(10)
y = np.random.rand(10)

distance = np.sqrt(np.sum((x - y)**2))
print("Array 1:", x)
print("Array 2:", y)
print("Euclidean Distance:", round(distance, 4))

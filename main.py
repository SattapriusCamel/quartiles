import numpy as np 
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns 

titan = pd.read_csv('Titanic Dataset.csv')
print(titan.head(5))
titan.isnull().sum()
age_q1 = np.quantile(titan['Age'], 0.25)
age_q2 = np.quantile(titan['Age'], 0.50)
age_q3 = np.quantile(titan['Age'], 0.75)
print("Age Quartiles")
print('Q1:',age_q1)
print('Q2:',age_q2)
print('Q3:',age_q3)
IQR_age = age_q3 - age_q1
print("interquartile range:", IQR_age,'\n\n')

plt.hist(titan['Age'])
plt.ylabel("Count of Passengers")
plt.xlabel("Age")
plt.show()

fare_q1 = np.quantile(titan['Fare'], 0.25)
fare_q2 = np.quantile(titan['Fare'], 0.50)
fare_q3 = np.quantile(titan['Fare'], 0.75)
print("Fare Quartiles")
print('Q1:',fare_q1)
print('Q2:',fare_q2)
print('Q3:',fare_q3)
IQR_fare = fare_q3 - fare_q1
print("interquartile range:", IQR_fare)

plt.hist(titan['Fare'], bins=np.arange(1,250,20))
plt.ylabel("Count of Passengers")
plt.xlabel("Fare")
plt.show()
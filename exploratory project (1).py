#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
df = pd.read_csv(r"C:\Users\jenish\Downloads\World Marriage Dataset (1).csv")

# Create a figure with subplots
plt.figure(figsize=(15, 10))

# 1. Distribution of Marital Status
plt.subplot(2, 2, 1)
status_counts = df['MaritalStatus'].value_counts()
sns.barplot(x=status_counts.index, y=status_counts.values)
plt.title('Distribution of Marital Status')
plt.xticks(rotation=45)

# 2. Gender Distribution
plt.subplot(2, 2, 2)
gender_counts = df['Sex'].value_counts()
plt.pie(gender_counts.values, labels=gender_counts.index, autopct='%1.1f%%')
plt.title('Gender Distribution')

# 3. Top 10 Countries with Most Data Points
plt.subplot(2, 2, 3)
country_counts = df['Country'].value_counts().head(10)
sns.barplot(x=country_counts.values, y=country_counts.index)
plt.title('Top 10 Countries by Data Points')

# 4. Data Collection Years Distribution
plt.subplot(2, 2, 4)
sns.histplot(data=df, x='Data Collection (Start Year)', bins=30)
plt.title('Distribution of Data Collection Years')

plt.tight_layout()
plt.show()

# Additional Analysis: Age Group Distribution
print("\nAge Group Distribution:")
print(df['AgeGroup'].value_counts())

# Data Source Analysis
print("\nData Source Distribution:")
print(df['Data Source'].value_counts())


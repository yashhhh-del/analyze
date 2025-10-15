import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import gender_guesser.detector as gender
from datetime import datetime

sns.set(style="whitegrid")


file_path = r"2000_dataset.csv"  # Windows path me r prefix zaruri

# Open file safely with encoding errors handled
with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
    df = pd.read_csv(f, parse_dates=['Last_Purchase_Date'], dayfirst=True)
    import os

print(file_path)
print(os.path.exists(file_path))


# Basic info
print("=== Data Info ===")
print(df.info())

print("\n=== First 5 Rows ===")
print(df.head())

print("\n=== Missing Values ===")
print(df.isnull().sum())
import pandas as pd

# CSV load karo
file_path = r"2000_dataset.csv"

# Name split karo
df[['First_Name', 'Last_Name']] = df['Name'].str.split(' ', n=1, expand=True)

# Check karo
print(df.head())

import pandas as pd
import matplotlib.pyplot as plt
import gender_guesser.detector as gender

# CSV load karo
file_path = r"2000_dataset.csv"

# Name split karo
df[['First_Name', 'Last_Name']] = df['Name'].str.split(' ', n=1, expand=True)

# Gender detect
d = gender.Detector()
df['Gender'] = df['First_Name'].apply(lambda x: d.get_gender(x))

# Map gender to Male/Female/Unknown
df['Gender'] = df['Gender'].replace({
    'male':'Male',
    'mostly_male':'Male',
    'female':'Female',
    'mostly_female':'Female',
    'andy':'Unknown'
})

# Pie chart
plt.figure(figsize=(6,6))
df['Gender'].value_counts().plot.pie(
    autopct='%1.1f%%',
    colors=['#66b3ff','#ff9999','#99ff99'],
    startangle=90
)
plt.title('Gender Distribution')
plt.show()

# Top 5 states with highest customers
top_states = df['State'].value_counts().head(5)
plt.figure(figsize=(8,6))
sns.barplot(x=top_states.index, y=top_states.values, palette='viridis')
plt.title('Top 5 States by Customer Count')
plt.ylabel('Number of Customers')
plt.show()

# Segment based on Purchase_Count
def purchase_segment(x):
    if x <= 5:
        return 'Low'
    elif x <= 12:
        return 'Medium'
    else:
        return 'High'

df['Purchase_Segment'] = df['Purchase_Count'].apply(purchase_segment)

# Average feedback per city
feedback_city = df.groupby('City')['Feedback_Score'].mean().sort_values(ascending=False)
plt.figure(figsize=(10,6))
sns.barplot(x=feedback_city.index, y=feedback_city.values, palette='magma')
plt.title('Average Feedback Score per City')
plt.ylabel('Average Feedback Score')
plt.xticks(rotation=45)
plt.show()

# Ensure Last_Purchase_Date is datetime
df['Last_Purchase_Date'] = pd.to_datetime(df['Last_Purchase_Date'])

# Average feedback over time (monthly)
feedback_time = df.groupby(df['Last_Purchase_Date'].dt.to_period('M'))['Feedback_Score'].mean()

plt.figure(figsize=(12,6))
feedback_time.plot(kind='line', marker='o')
plt.title('Average Feedback Over Time')
plt.xlabel('Month')
plt.ylabel('Average Feedback Score')
plt.show()

plt.figure(figsize=(8,6))
sns.scatterplot(
    x='Purchase_Count', 
    y='Feedback_Score', 
    hue='Gender', 
    data=df, 
    palette='Set1'
)
plt.title('Purchase Count vs Feedback Score')
plt.show()

df.to_csv(r"C:\Users\yashg\OneDrive\Desktop\project1\2000_dataset_cleaned.csv", index=False)
print("✅ Cleaned dataset saved successfully!")


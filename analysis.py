# -*- coding: utf-8 -*-
# """
# تحلیل آماری دورکاری و سلامت روان (نسخه 2 - نهایی)
# این کد با دیتاست 'Impact_of_Remote_Work_on_Mental_Health.csv' هماهنگ شده است.
# """

# --- 1. Import Libraries ---
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# import numpy as np # دیگر نیازی به این نیست، اما برای اطلاع

print("--- Project: Remote Work and Mental Health Analysis (Final Version 2) ---")

# --- 2. Load the Local Dataset ---
file_name = "Impact_of_Remote_Work_on_Mental_Health.csv" 
print(f"\nStep 1: Loading dataset '{file_name}'...")

try:
    df = pd.read_csv(file_name)
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print(f"\n--- ERROR ---")
    print(f"File not found: '{file_name}'")
    print("Please make sure the CSV file is in the same folder as this script.")
    exit()

# --- 3. Data Cleaning ---
print("\nStep 2: Cleaning data...")
original_rows = len(df)
df.dropna(inplace=True)
cleaned_rows = len(df)
print(f"Original shape: {original_rows} rows. Shape after dropping missing values: {cleaned_rows} rows.")

# --- 4. Data Analysis and Visualization ---
print("\nStep 3: Generating visualizations...")

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("viridis")

# نمودار ۱: رضایت از دورکاری
plt.figure(figsize=(12, 7))
ax1 = sns.countplot(
    data=df,
    x='Work_Location',
    hue='Satisfaction_with_Remote_Work',
    order=['Remote', 'Hybrid', 'Onsite'],
    hue_order=['Satisfied', 'Neutral', 'Unsatisfied']
)
ax1.set_title('Satisfaction with Remote Work by Work Location', fontsize=18, weight='bold')
ax1.set_xlabel('Work Location', fontsize=14)
ax1.set_ylabel('Employee Count', fontsize=14)
plt.legend(title='Satisfaction Level')
plt.savefig('satisfaction_by_location.png', dpi=300, bbox_inches='tight')
print("Saved 'satisfaction_by_location.png'")


# نمودار ۲: سطح استرس
plt.figure(figsize=(12, 7))
ax2 = sns.countplot(
    data=df,
    x='Work_Location',
    hue='Stress_Level',
    order=['Remote', 'Hybrid', 'Onsite'],
    hue_order=['Low', 'Medium', 'High']
)
ax2.set_title('Stress Levels Across Different Work Locations', fontsize=18, weight='bold')
ax2.set_xlabel('Work Location', fontsize=14)
ax2.set_ylabel('Employee Count', fontsize=14)
plt.legend(title='Stress Level')
plt.savefig('stress_level_by_location.png', dpi=300, bbox_inches='tight')
print("Saved 'stress_level_by_location.png'")


# نمودار ۳: تعادل کار و زندگی
plt.figure(figsize=(12, 7))
ax3 = sns.countplot(
    data=df,
    x='Work_Location',
    hue='Work_Life_Balance_Rating',
    order=['Remote', 'Hybrid', 'Onsite']
)
ax3.set_title('Work-Life Balance Rating by Work Location', fontsize=18, weight='bold')
ax3.set_xlabel('Work Location', fontsize=14)
ax3.set_ylabel('Employee Count', fontsize=14)
plt.legend(title='Work-Life Balance (1=Poor, 5=Excellent)')
plt.savefig('work_life_balance_by_location.png', dpi=300, bbox_inches='tight')
print("Saved 'work_life_balance_by_location.png'")


# نمودار ۴: ماتریس همبستگی
print("\nGenerating correlation heatmap (Bonus Plot)...")
# FIX: 'pd.np.number' is deprecated. Use 'number' string instead.
numeric_cols = df.select_dtypes(include='number').columns.tolist() # <--- خط اصلاح شده
plt.figure(figsize=(14, 10))
correlation_matrix = df[numeric_cols].corr()
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=.5)
plt.title('Correlation Matrix of Numeric Variables', fontsize=18, weight='bold')
plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
print("Saved 'correlation_matrix.png'")

print("\n--- Analysis Complete! ---")
print("All 4 plots have been successfully generated. Check your project folder.")

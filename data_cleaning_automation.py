"""
Project: Data Cleaning Automation
Author: Fathima Farha
Description:
This script automates the data cleaning process for CSV files.
It removes duplicates, handles missing values, standardizes column names,
and saves the cleaned version as a new file.

Libraries used:
- pandas

Usage:
1. Place your raw CSV file in the same directpory as this script.
2. Run the script: python data_cleaning_automation.py
3. Enter your file name when prompted.
4. A cleaned CSV file will be saved in the same directory.
"""

import pandas as pd
import os

def clean_data(file_path):
    # Load the CSV file
    df = pd.read_csv(file_path)
    print("\n✅ File loaded successfully!")
    print(f"Initial shape: {df.shape}")

    # Remove duplicate rows
    df = df.drop_duplicates()
    print(f"✅ Duplicates removed. Shape: {df.shape}")

    # Handle missing values - fill numeric with median, text with mode
    for column in df.columns:
        if df[column].dtype == 'object':
            df[column].fillna(df[column].mode()[0], inplace=True)
        else:
            df[column].fillna(df[column].median(), inplace=True)
    print("✅ Missing values handled.")

    # Standardize column names (lowercase and replace spaces)
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    print("✅ Column names standardized.")

    # Save cleaned data
    cleaned_file = "cleaned_" + os.path.basename(file_path)
    df.to_csv(cleaned_file, index=False)
    print(f"🎉 Cleaned data saved as: {cleaned_file}")

if __name__ == "__main__":
    print("📊 Data Cleaning Automation Script")
    file_name = input("Enter your CSV file name (with extension): ")

    if os.path.exists(file_name):
        clean_data(file_name)
    else:
        print("❌ File not found. Please check the name and try again.")

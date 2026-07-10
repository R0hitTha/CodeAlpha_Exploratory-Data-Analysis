# ==========================================
# CodeAlpha Internship
# Task 2 - Exploratory Data Analysis (EDA)
# Author : Rohit Singh Bisht
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
import os

print("=" * 60)
print("        EXPLORATORY DATA ANALYSIS PROJECT")
print("=" * 60)

# ==========================================
# Load Dataset
# ==========================================

print("\nLoading Dataset...\n")

df = pd.read_csv("books.csv")

print("Dataset Loaded Successfully!")

# ==========================================
# Display Dataset Information
# ==========================================

print("\n" + "="*60)
print("DATASET OVERVIEW")
print("="*60)

print("\nFirst 5 Rows")
print(df.head())

print("\nLast 5 Rows")
print(df.tail())

print("\nDataset Shape")
print(df.shape)

print("\nColumn Names")
print(df.columns.tolist())

print("\nData Types")
print(df.dtypes)

# ==========================================
# Missing Values
# ==========================================

print("\n" + "="*60)
print("MISSING VALUES")
print("="*60)

print(df.isnull().sum())

# ==========================================
# Duplicate Values
# ==========================================

print("\n" + "="*60)
print("DUPLICATE RECORDS")
print("="*60)

print(df.duplicated().sum())

# ==========================================
# Data Cleaning
# ==========================================

print("\nCleaning Price Column...")

df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .str.replace("�", "", regex=False)
    .str.strip()
)

df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
print("Price Column Converted to Float")

# ==========================================
# Statistical Summary
# ==========================================

print("\n" + "="*60)
print("STATISTICAL SUMMARY")
print("="*60)

print(df.describe())

# ==========================================
# Basic Statistics
# ==========================================

average_price = df["Price"].mean()
highest_price = df["Price"].max()
lowest_price = df["Price"].min()

print("\nAverage Price :", round(average_price,2))
print("Highest Price :", highest_price)
print("Lowest Price :", lowest_price)

# ==========================================
# Rating Distribution
# ==========================================

print("\nRating Counts")

rating_counts = df["Rating"].value_counts()

print(rating_counts)

# ==========================================
# Availability
# ==========================================

print("\nAvailability")

availability = df["Availability"].value_counts()

print(availability)

# ==========================================
# Top 10 Expensive Books
# ==========================================

print("\nTop 10 Expensive Books")

top10 = df.nlargest(10, "Price")

print(top10[["Title","Price"]])

# ==========================================
# Create Charts Folder
# ==========================================

if not os.path.exists("charts"):
    os.makedirs("charts")

# ==========================================
# Chart 1
# Rating Distribution
# ==========================================

plt.figure(figsize=(8,5))

rating_counts.plot(kind="bar")

plt.title("Book Rating Distribution")

plt.xlabel("Rating")

plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("charts/rating_distribution.png")

plt.close()

# ==========================================
# Chart 2
# Price Distribution
# ==========================================

plt.figure(figsize=(8,5))

plt.hist(df["Price"], bins=15)

plt.title("Price Distribution")

plt.xlabel("Price (£)")

plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("charts/price_distribution.png")

plt.close()

# ==========================================
# Chart 3
# Average Price by Rating
# ==========================================

avg_price = df.groupby("Rating")["Price"].mean()

plt.figure(figsize=(8,5))

avg_price.plot(kind="bar")

plt.title("Average Price by Rating")

plt.xlabel("Rating")

plt.ylabel("Average Price")

plt.tight_layout()

plt.savefig("charts/average_price_by_rating.png")

plt.close()

# ==========================================
# Chart 4
# Top 10 Expensive Books
# ==========================================

plt.figure(figsize=(12,6))

plt.bar(top10["Title"], top10["Price"])

plt.xticks(rotation=90)

plt.title("Top 10 Most Expensive Books")

plt.xlabel("Book")

plt.ylabel("Price (£)")

plt.tight_layout()

plt.savefig("charts/top10_expensive_books.png")

plt.close()

# ==========================================
# Generate Report
# ==========================================

report = f"""
==========================================
EXPLORATORY DATA ANALYSIS REPORT
==========================================

Total Books               : {len(df)}

Number of Columns         : {len(df.columns)}

Average Price             : £{average_price:.2f}

Highest Price             : £{highest_price}

Lowest Price              : £{lowest_price}

Most Common Rating        : {df['Rating'].mode()[0]}

Availability

{availability.to_string()}

Missing Values

{df.isnull().sum().to_string()}

Duplicate Records

{df.duplicated().sum()}

==========================================
Project Completed Successfully
==========================================
"""

with open("eda_report.txt","w") as file:
    file.write(report)

# ==========================================
# Save Clean Dataset
# ==========================================

df.to_csv("cleaned_books.csv", index=False)

# ==========================================
# Completion Message
# ==========================================

print("\n" + "="*60)
print("EDA COMPLETED SUCCESSFULLY")
print("="*60)

print("Files Generated")

print("Generated: cleaned_books.csv")
print("Generated: eda_report.txt")
print("Generated: charts/rating_distribution.png")
print("Generated: charts/price_distribution.png")
print("Generated: charts/average_price_by_rating.png")
print("Generated: charts/top10_expensive_books.png")

print("="*60)
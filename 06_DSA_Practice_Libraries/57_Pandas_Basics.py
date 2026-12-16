# Day 57 - Pandas Basics
# 100 Days of Code Challenge
# Pandas = Excel jaisi Table Python mein

import pandas as pd

print("===== 🐼 PANDAS BASICS =====")

# ========== 1. DataFrame Banana - Jaise Excel ki Table ==========
print("\n--- 1. DataFrame Banana ---")
data = {
    "Name": ["Sakshi", "Aarav", "Priya", "Rohan", "Ananya"],
    "Age": [19, 20, 19, 21, 20],
    "City": ["Meerut", "Delhi", "Noida", "Meerut", "Delhi"],
    "Marks": [95, 88, 92, 75, 85]
}

df = pd.DataFrame(data)
print(df)

# ========== 2. Table ko Samjho ==========
print("\n--- 2. Table ki Jankari ---")
print(f"Shape (Rows, Columns): {df.shape}")
print(f"Columns ke Naam: {list(df.columns)}")
print("\nPehle 3 Rows (head):")
print(df.head(3))
print("\nAakhri 2 Rows (tail):")
print(df.tail(2))

# ========== 3. Ek Column Chunna ==========
print("\n--- 3. Ek Column Chunna ---")
print("Sirf Naam:")
print(df["Name"])
print(f"\nSabke Marks ka Average: {df['Marks'].mean():.2f}")
print(f"Sabse Zyada Marks: {df['Marks'].max()}")
print(f"Sabse Kam Marks: {df['Marks'].min()}")

# ========== 4. Filter - Condition se Chunna ==========
print("\n--- 4. Filter Karna ---")
print("Jinke Marks 90 se zyada hain:")
print(df[df["Marks"] > 90])

print("\nJo Meerut se hain:")
print(df[df["City"] == "Meerut"])

# ========== 5. Naya Column Banana ==========
print("\n--- 5. Naya Column Banana ---")
# Marks se Result nikalo
df["Result"] = df["Marks"].apply(lambda x: "Pass ✅" if x >= 80 else "Need Practice 📚")
print(df)

# ========== 6. Sort Karna ==========
print("\n--- 6. Sort Karna ---")
print("Marks ke hisaab se Bade se Chhota:")
print(df.sort_values(by="Marks", ascending=False))

# ========== 7. Group By - City wise Average ==========
print("\n--- 7. Group By ---")
print("Har City ka Average Marks:")
print(df.groupby("City")["Marks"].mean())

# ========== 8. Mini Project: Apna Data ==========
print("\n--- 8. Mini Project: Friends ka Data ---")
print("Topper kaun hai?")
topper = df.loc[df["Marks"].idxmax()]
print(f"🏆 Topper: {topper['Name']} - {topper['Marks']} Marks, City: {topper['City']}")
print(f"\nTotal Students: {len(df)}")
print(f"Class Average: {df['Marks'].mean():.2f}")

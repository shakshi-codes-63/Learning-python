import pandas as pd
import matplotlib.pyplot as plt

# 1. Data banana - jaise Excel me hota hai
data = {
    'Name': ['Sakshi', 'Priya', 'Riya', 'Anu', 'Neha'],
    'Hindi': [85, 78, 92, 65, 88],
    'Maths': [90, 82, 95, 70, 80],
    'Science': [92, 85, 88, 72, 90]
}

df = pd.DataFrame(data)
print("Hamari Table:")
print(df)

# 2. Total aur Average nikalna
df['Total'] = df['Hindi'] + df['Maths'] + df['Science']
df['Average'] = df['Total'] / 3

print("\nTotal aur Average ke saath:")
print(df)

# 3. Sabse zyada marks wala
topper = df.loc[df['Total'].idxmax()]
print(f"\nTopper hai: {topper['Name']} - {topper['Total']} marks")

# 4. Graph banana - Kisne kitne marks liye
plt.figure(figsize=(8, 4))
plt.bar(df['Name'], df['Total'], color='pink')
plt.title('Total Marks - Sabka Comparison')
plt.xlabel('Students')
plt.ylabel('Total Marks')
plt.show()

print("Day 60 Complete - Project 1 ban gaya!")

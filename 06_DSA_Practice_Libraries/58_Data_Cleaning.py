import pandas as pd

# 1. Ganda (Dirty) Data banana
data = {
    'Name': ['Sakshi', 'Aman', 'Sakshi', 'Riya', None, 'Priya'],
    'Age': [19, None, 19, 22, 20, 21],
    'City': ['Delhi', 'delhi', 'DELHI', 'Noida', 'Noida', None],
    'Marks': [85, 90, 85, 78, 88, 92]
}

df = pd.DataFrame(data)
print("--- Pehle ka Ganda Data ---")
print(df)

# 2. Missing values hatana / bharna
df = df.dropna(subset=['Name'])
df['Age'] = df['Age'].fillna(df['Age'].mean())
df['City'] = df['City'].fillna('Unknown')

# 3. Duplicate hatana
df = df.drop_duplicates()

# 4. City ko ek jaisa karna
df['City'] = df['City'].str.lower()

print("\n--- Saaf (Clean) Data ---")
print(df)

# 5. Check karo koi missing to nahi bacha
print("\n--- Koi Missing Bacha? ---")
print(df.isnull().sum())

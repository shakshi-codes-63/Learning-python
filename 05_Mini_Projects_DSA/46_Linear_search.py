# Day 46 - DSA Basics: Linear Search
# 100 Days of Code Challenge

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # Index return karo jahan mila
    return -1  # Nahi mila

# Test karte hain
numbers = [10, 25, 30, 45, 50, 65, 70, 85, 90]
print("List:", numbers)

target = int(input("\nKonsa number search karna hai? "))

result = linear_search(numbers, target)

if result != -1:
    print(f"✅ {target} mil gaya! Index: {result}")
else:
    print(f"❌ {target} list mein nahi hai!")

# --- Dusra Example: Naam Search ---
print("\n--- Naam Search ---")
names = ["Sakshi", "Rahul", "Priya", "Amit", "Sneha"]
print("Names:", names)

search_name = input("Konsa naam search karna hai? ")

found = False
for i, name in enumerate(names):
    if name.lower() == search_name.lower():
        print(f"✅ {name} mil gaya! Index: {i}")
        found = True
        break

if not found:
    print("❌ Naam nahi mila!")

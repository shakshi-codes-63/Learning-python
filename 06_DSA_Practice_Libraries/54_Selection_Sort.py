# Day 54 - DSA Practice: Selection Sort
# 100 Days of Code Challenge
# Har baar sabse chhota number dhundho aur aage rakh do

def selection_sort(arr):
    n = len(arr)
    print(f"Start: {arr}\n")
    
    # Har position ke liye
    for i in range(n):
        # Maan lo i wali position par hi sabse chhota hai
        min_index = i
        
        # Baaki bache hue mein sabse chhota dhundho
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        
        # Agar koi aur chhota mila, to swap kar do
        if min_index != i:
            print(f"Step {i+1}: {arr[i]} aur {arr[min_index]} ko swap karo")
            arr[i], arr[min_index] = arr[min_index], arr[i]
        else:
            print(f"Step {i+1}: {arr[i]} pehle se sahi jagah par hai")
            
        print(f"   Ab list: {arr}\n")
    
    return arr

# --- Test 1 ---
print("===== 🔃 SELECTION SORT =====")
nums = [64, 25, 12, 22, 11]
print(f"Original List: {nums}\n")

sorted_nums = selection_sort(nums.copy())
print(f"✅ Final Sorted List: {sorted_nums}")

# --- Test 2: User se Input ---
print("\n--- Apni List Try Karo ---")
user_nums = [int(x.strip()) for x in input("Numbers daalo (comma se, jaise 64,25,12,22,11): ").split(",")]

print(f"\nTumhari List: {user_nums}")
result = selection_sort(user_nums)
print(f"✅ Sorted: {result}")

# --- Bubble Sort vs Selection Sort ---
print("\n--- Difference Yaad Rakho ---")
print("Bubble Sort: Paas wale do ko compare karke swap karta hai")
print("Selection Sort: Poori list mein sabse chhota dhundh ke aage rakhta hai")
print("Dono ka Time: O(n^2)")

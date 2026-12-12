# Day 53 - DSA Practice: Find Max / Min
# 100 Days of Code Challenge
# Bina max() / min() use kiye, khud se logic se dhundho

def find_max_min(arr):
    # Pehla number hi sabse bada aur sabse chhota maan lo
    max_num = arr[0]
    min_num = arr[0]

    for num in arr:
        if num > max_num:
            max_num = num
        if num < min_num:
            min_num = num
    
    return max_num, min_num

def find_second_largest(arr):
    # Sabse bada aur dusra sabse bada
    largest = arr[0]
    second = arr[0]

    for num in arr:
        if num > largest:
            second = largest
            largest = num
        elif num > second and num != largest:
            second = num
    
    return second

# --- Test 1 ---
print("===== 🔍 FIND MAX / MIN =====")
nums = [12, 45, 2, 67, 34, 89, 23, 5]
print(f"List: {nums}")

max_val, min_val = find_max_min(nums)
print(f"✅ Sabse Bada (Max): {max_val}")
print(f"✅ Sabse Chhota (Min): {min_val}")
print(f"✅ Second Largest: {find_second_largest(nums)}")

# --- Test 2: User se Input ---
print("\n--- Apni List Try Karo ---")
user_nums = [int(x.strip()) for x in input("Numbers daalo (comma se, jaise 5,12,3,99): ").split(",")]

max_val, min_val = find_max_min(user_nums)
print(f"\nTumhari List: {user_nums}")
print(f"✅ Max: {max_val}")
print(f"✅ Min: {min_val}")
print(f"✅ Second Largest: {find_second_largest(user_nums)}")
print(f"✅ Difference (Max - Min): {max_val - min_val}")

# --- Bonus: Kitne bade hain? ---
print("\n--- Bonus: Count ---")
print(f"Total numbers: {len(user_nums)}")
print(f"Sum: {sum(user_nums)}")
print(f"Average: {sum(user_nums) / len(user_nums):.2f}")

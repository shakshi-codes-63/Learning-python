# Day 56 - NumPy Basics
# 100 Days of Code Challenge
# NumPy = Numbers ke liye super-fast List

import numpy as np

print("===== 🧮 NUMPY BASICS =====")

# ========== 1. List vs NumPy Array ==========
print("\n--- 1. List vs Array ---")
normal_list = [1, 2, 3, 4, 5]
numpy_arr = np.array([1, 2, 3, 4, 5])

print(f"Normal List: {normal_list}")
print(f"NumPy Array: {numpy_arr}")
print(f"List + 10 = Error / Repeat hoga, par Array + 10 = {numpy_arr + 10}")
print("Matlab: Array par ek saath poora maths ho jata hai!")

# ========== 2. Array Banana ==========
print("\n--- 2. Array Banana ---")
print(f"Zeros (3): {np.zeros(3)}")
print(f"Ones (3): {np.ones(3)}")
print(f"Range 1 to 10: {np.arange(1, 11)}")
print(f"Range 0 to 100, 5-5 ka gap: {np.arange(0, 101, 5)}")

# 2D Array (Matrix) - Jaise Marks ki Table
print("\n--- 2D Array (Matrix) ---")
marks = np.array([
    [85, 90, 78],  # Sakshi
    [70, 88, 92],  # Aarav
    [95, 85, 80]   # Priya
])
print(marks)
print(f"Shape (Rows, Columns): {marks.shape}")

# ========== 3. Maths Ek Saath ==========
print("\n--- 3. Maths Ek Saath ---")
a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])
print(f"a = {a}, b = {b}")
print(f"a + b = {a + b}")
print(f"a - b = {a - b}")
print(f"a * b = {a * b}")
print(f"a * 2 = {a * 2}")
print(f"a ka Square = {a ** 2}")

# ========== 4. Useful Functions ==========
print("\n--- 4. Useful Functions ---")
scores = np.array([45, 78, 92, 65, 88, 95, 55])
print(f"Scores: {scores}")
print(f"Total (Sum): {np.sum(scores)}")
print(f"Average (Mean): {np.mean(scores):.2f}")
print(f"Sabse Bada (Max): {np.max(scores)}")
print(f"Sabse Chhota (Min): {np.min(scores)}")
print(f"Sorted: {np.sort(scores)}")
print(f"90 se zyada wale: {scores[scores > 90]}")

# ========== 5. Apna Example: Marks Calculator ==========
print("\n--- 5. Mini Project: Class Marks ---")
# 5 students ke 3 subjects ke marks
all_marks = np.array([
    [85, 90, 78],
    [70, 88, 92],
    [95, 85, 80],
    [60, 75, 70],
    [100, 95, 98]
])

print(f"Har student ka Average: {np.mean(all_marks, axis=1)}")
print(f"Har subject ka Average: {np.mean(all_marks, axis=0)}")
print(f"Class ka Topper Marks (Max): {np.max(all_marks)}")
print(f"Class ka Overall Average: {np.mean(all_marks):.2f}")

# ========== 6. User Input ==========
print("\n--- Apna Try Karo ---")
user_nums = [int(x.strip()) for x in input("Numbers daalo (comma se): ").split(",")]
arr = np.array(user_nums)
print(f"Tumhara Array: {arr}")
print(f"Sum: {np.sum(arr)}, Mean: {np.mean(arr):.2f}, Max: {np.max(arr)}, Min: {np.min(arr)}")
print(f"Double: {arr * 2}")

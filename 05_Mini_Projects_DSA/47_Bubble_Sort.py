# Day 47 - DSA Basics: Bubble Sort
# 100 Days of Code Challenge

def bubble_sort(arr):
    n = len(arr)
    print(f"Start: {arr}")
    
    for i in range(n):
        # Har round mein sabse bada number end mein chala jata hai
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap karo agar pehla bada hai
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        print(f"Pass {i+1}: {arr}")
    
    return arr

# Test karte hain
numbers = [64, 34, 25, 12, 22, 11, 90]
print("Original List:", numbers)
print("\n--- Sorting Start ---")

sorted_numbers = bubble_sort(numbers.copy())

print("\n--- Final Sorted List ---")
print(sorted_numbers)

# --- Dusra Example: User se input lekar ---
print("\n--- Apni List Sort Karo ---")
user_input = input("Numbers daalo (comma se alag karke, jaise 5,2,8,1): ")
user_list = [int(x.strip()) for x in user_input.split(",")]

print("Tumhari List:", user_list)
sorted_user_list = bubble_sort(user_list.copy())
print("Sorted:", sorted_user_list)

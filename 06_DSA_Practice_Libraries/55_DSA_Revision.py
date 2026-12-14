# Day 55 - DSA Revision: Day 46 to 54 ka Full Revision
# 100 Days of Code Challenge

print("===== 📚 DSA REVISION TEST - Day 46 to 54 =====")

# ========== Q1: LINEAR SEARCH (Day 46) ==========
print("\n--- Q1: Linear Search (Day 46) ---")
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

nums = [10, 20, 30, 40, 50]
print(f"List: {nums}, Target: 30")
print(f"Answer: Index {linear_search(nums, 30)} par mila")

# ========== Q2: BUBBLE SORT (Day 47) ==========
print("\n--- Q2: Bubble Sort (Day 47) ---")
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

print(f"Unsorted: [5, 2, 9, 1]")
print(f"Sorted: {bubble_sort([5, 2, 9, 1])}")

# ========== Q3: STACK (Day 48) ==========
print("\n--- Q3: Stack - LIFO (Day 48) ---")
stack = []
stack.append("Plate 1")
stack.append("Plate 2")
stack.append("Plate 3")
print(f"Stack: {stack}")
print(f"Pop kiya: {stack.pop()} -> Ab bacha: {stack}")
print("Yaad rakho: Last In, First Out!")

# ========== Q4: QUEUE (Day 49) ==========
print("\n--- Q4: Queue - FIFO (Day 49) ---")
from collections import deque
queue = deque(["Sakshi", "Aarav", "Priya"])
print(f"Queue: {list(queue)}")
print(f"Pehle niklega: {queue.popleft()} -> Ab bacha: {list(queue)}")
print("Yaad rakho: First In, First Out!")

# ========== Q5: BINARY SEARCH (Day 50) ==========
print("\n--- Q5: Binary Search (Day 50) ---")
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

sorted_list = [10, 20, 30, 40, 50, 60]
print(f"Sorted List: {sorted_list}, Target: 50")
print(f"Answer: Index {binary_search(sorted_list, 50)} par mila")

# ========== Q6: TWO SUM (Day 51) ==========
print("\n--- Q6: Two Sum (Day 51) ---")
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i

print(f"List: [2, 7, 11, 15], Target: 9")
print(f"Answer: {two_sum([2, 7, 11, 15], 9)} -> 2 + 7 = 9")

# ========== Q7: VALID PARENTHESES (Day 52) ==========
print("\n--- Q7: Valid Parentheses (Day 52) ---")
def is_valid(s):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for char in s:
        if char in '([{':
            stack.append(char)
        elif char in ')]}':
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0

print(f"()[]{{}} -> {is_valid('()[]{}')} (Valid hai)")
print(f"(] -> {is_valid('(]')} (Invalid hai)")

# ========== Q8: MAX / MIN (Day 53) ==========
print("\n--- Q8: Max / Min (Day 53) ---")
arr = [12, 45, 2, 67, 34]
print(f"List: {arr}")
print(f"Max: {max(arr)}, Min: {min(arr)}")

# ========== Q9: SELECTION SORT (Day 54) ==========
print("\n--- Q9: Selection Sort (Day 54) ---")
def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr

print(f"Unsorted: [64, 25, 12, 22, 11]")
print(f"Sorted: {selection_sort([64, 25, 12, 22, 11])}")

print("\n===== 🎉 DSA BASICS COMPLETE! =====")
print("Day 46-55 khatam! Kal se Libraries (NumPy) start hogi.")
print("Score khud ko do: 9/9 aaya to perfect!")

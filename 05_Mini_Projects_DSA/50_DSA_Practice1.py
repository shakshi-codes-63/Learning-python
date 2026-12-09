# Day 50 - DSA Practice Day 1
# 100 Days of Code Challenge
# Topics: Binary Search + Reverse String (Stack se)

# ========== PRACTICE 1: BINARY SEARCH ==========
# Linear Search se fast hai, lekin list sorted honi chahiye
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2  # Beech wala index
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1  # Right side mein dhundho
        else:
            right = mid - 1  # Left side mein dhundho
            
    return -1

print("===== 🔍 BINARY SEARCH =====")
sorted_list = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
print("Sorted List:", sorted_list)

target = int(input("Konsa number dhundhna hai? "))
result = binary_search(sorted_list, target)

if result != -1:
    print(f"✅ {target} mil gaya! Index: {result}")
else:
    print(f"❌ {target} nahi mila!")

# ========== PRACTICE 2: REVERSE STRING (Stack se) ==========
print("\n===== ↩️ REVERSE STRING (Stack Use Karke) =====")

def reverse_string(s):
    stack = []
    
    # Pehle saare letters stack mein daalo (push)
    for char in s:
        stack.append(char)
    
    # Ab ek-ek karke nikalo (pop) - ulta order milega
    reversed_s = ""
    while stack:
        reversed_s += stack.pop()
        
    return reversed_s

text = input("Ek word ya naam likho: ")
print(f"Original: {text}")
print(f"Reversed: {reverse_string(text)}")

# ========== PRACTICE 3: PALINDROME CHECK ==========
print("\n===== ✨ PALINDROME CHECK =====")
# Palindrome = ulta karne par bhi same word (jaise "madam", "naman")

def is_palindrome(s):
    s = s.lower()
    return s == reverse_string(s)

word = input("Palindrome check karne ke liye word likho: ")
if is_palindrome(word):
    print(f"✅ '{word}' ek Palindrome hai!")
else:
    print(f"❌ '{word}' Palindrome nahi hai!")

# Day 51 - DSA Practice: Two Sum Problem
# 100 Days of Code Challenge
# Question: List mein do number dhundho jinka jod (sum) = target ho

def two_sum(nums, target):
    # Hum dictionary use karenge taaki fast ho jaye
    seen = {}  # number -> uska index
    
    for i, num in enumerate(nums):
        need = target - num  # Humein kitna aur chahiye?
        
        if need in seen:
            # Mil gaya! Pehle wala index aur abhi wala index
            return [seen[need], i]
        
        seen[num] = i  # Is number ko yaad rakho
    
    return None

# --- Test 1 ---
print("===== 🎯 TWO SUM PROBLEM =====")
nums = [2, 7, 11, 15]
target = 9

print(f"List: {nums}")
print(f"Target: {target}")
print(f"Answer: Index {two_sum(nums, target)}")
print(f"Matlab: {nums[0]} + {nums[1]} = {target}")

# --- Test 2 ---
print("\n--- Dusra Example ---")
nums2 = [3, 2, 4]
target2 = 6
print(f"List: {nums2}, Target: {target2}")
print(f"Answer: Index {two_sum(nums2, target2)}")

# --- Test 3: User se input ---
print("\n--- Apni List Try Karo ---")
user_nums = [int(x.strip()) for x in input("Numbers daalo (comma se, jaise 2,7,11,15): ").split(",")]
user_target = int(input("Target sum kya hai? "))

result = two_sum(user_nums, user_target)

if result:
    print(f"✅ Mil gaya! Index {result}")
    print(f"{user_nums[result[0]]} + {user_nums[result[1]]} = {user_target}")
else:
    print("❌ Koi do number ka sum target ke barabar nahi hai!")

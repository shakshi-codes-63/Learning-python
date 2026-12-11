# Day 52 - DSA Practice: Valid Parentheses
# 100 Days of Code Challenge
# Question: Brackets sahi order mein band ho rahe hain ya nahi?

def is_valid(s):
    stack = []
    # Har closing bracket ka matching opening bracket
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            # Opening bracket hai -> Stack mein daalo
            stack.append(char)
        elif char in ')]}':
            # Closing bracket hai
            if not stack:
                # Stack khaali hai, band karne ke liye kuch hai hi nahi
                return False
            if stack.pop() != pairs[char]:
                # Jo nikla wo match nahi hua
                return False
    
    # Aakhir mein stack khaali hona chahiye, matlab sab band ho gaye
    return len(stack) == 0

# --- Test Cases ---
print("===== ✅ VALID PARENTHESES CHECKER =====")

tests = [
    "()",
    "()[]{}",
    "(]",
    "([)]",
    "{[]}",
    "((()))",
    "((()",
    "([{}])",
    ""
]

for t in tests:
    result = is_valid(t)
    status = "✅ VALID" if result else "❌ INVALID"
    print(f"{t}  ->  {status}")

# --- User se Input ---
print("\n--- Apna Try Karo ---")
user_input = input("Koi brackets likho (jaise ()[]{} ): ")
if is_valid(user_input):
    print(f"✅ '{user_input}' sahi hai! Sab brackets sahi se band hue.")
else:
    print(f"❌ '{user_input}' galat hai! Koi bracket khula reh gaya ya galat order hai.")

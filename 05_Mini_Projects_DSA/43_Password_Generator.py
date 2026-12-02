# Day 43 - Project 4 - Password Generator
# Author: shakshi-codes-63
import random
import string  # Letters, Numbers, Symbols ke liye

print("--- Day 43 - Project 4: Password Generator ---")

def generate_password(length=12):
    # Characters ka collection
    letters = string.ascii_letters  # a-z, A-Z
    digits = string.digits          # 0-9
    symbols = "!@#$%&*"

    all_chars = letters + digits + symbols

    password = ""
    for i in range(length):
        password += random.choice(all_chars)  # Random character choose karo

    return password

# 5 Strong Passwords banao
print("\nTumhare 5 Strong Passwords:")
for i in range(1, 6):
    pwd = generate_password(12)
    print(f"{i}. {pwd}")

# Extra Practice - Tumhara Task
print("\n--- Tumhara Task ka Example ---")
# Sirf Numbers wala PIN banao (4-digit)
def generate_pin():
    pin = ""
    for i in range(4):
        pin += random.choice(string.digits)
    return pin

print(f"Tumhara 4-digit PIN: {generate_pin()}")

print("\n--- Day 43 Complete ---")

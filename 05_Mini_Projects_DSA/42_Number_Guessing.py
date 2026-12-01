# Day 42 - Project 3 - Number Guessing Game
# Author: shakshi-codes-63
import random  # Random number ke liye

print("--- Day 42 - Project 3: Number Guessing Game ---")
print("Maine 1 se 50 ke beech ek number socha hai!")

secret = random.randint(1, 50)  # 1-50 ke beech random number
attempts = 0
max_attempts = 5

print(f"Tumhare paas {max_attempts} chances hain. Chalo start!")

while attempts < max_attempts:
    guess = int(input(f"Chance {attempts + 1}: Number guess karo (1-50): "))
    attempts += 1

    if guess == secret:
        print(f"\n🎉 BADHAI HO! Sahi guess kiya! Number tha {secret}")
        print(f"Tumne {attempts} chances me jeet liya!")
        break
    elif guess < secret:
        print("Chota hai! Bada number socho.")
    else:
        print("Bada hai! Chota number socho.")
else:
    print(f"\nGame Over! Number tha {secret}. Phir try karo!")

# Extra Practice - Tumhara Task
print("\n--- Tumhara Task ka Example ---")
# 1 se 10 tak random number nikalna seekho
random_number = random.randint(1, 10)
print(f"1-10 me random number: {random_number}")

print("\n--- Day 42 Complete ---")

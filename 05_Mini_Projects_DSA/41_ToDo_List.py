# Day 41 - Project 2 - To-Do List App
# Author: shakshi-codes-63
print("--- Day 41 - Project 2: To-Do List ---")

# To-Do List - Khali List se start
todo_list = []

def show_tasks():
    print("\n--- Tumhare Tasks ---")
    if len(todo_list) == 0:
        print("Koi task nahi hai! Add karo.")
    else:
        for i, task in enumerate(todo_list, 1):
            print(f"{i}. {task}")

def add_task(task):
    todo_list.append(task)
    print(f"Add hua: {task}")

def remove_task(number):
    if 1 <= number <= len(todo_list):
        removed = todo_list.pop(number - 1)
        print(f"Remove hua: {removed}")
    else:
        print("Galat number!")

# Practice ke liye tasks add karo
print("\n--- Tasks Add Karo ---")
add_task("Python padhna")
add_task("GitHub pe code upload karna")
add_task("OOPs practice karna")
add_task("DSA samajhna")

show_tasks()

# Ek task remove karo
print("\n--- Task Complete Hua ---")
remove_task(2)  # GitHub wala complete
show_tasks()

# Extra Practice - Tumhara Task
print("\n--- Tumhara Task ka Example ---")
# Ek Task ko 'Done' mark karna seekho
# Socho todo_list me 'Python padhna' hai, usko 'Python padhna [DONE]' kar do
if "Python padhna" in todo_list:
    index = todo_list.index("Python padhna")
    todo_list[index] = "Python padhna [DONE]"
    print("Task DONE mark ho gaya!")
show_tasks()

print("\n--- Day 41 Complete ---")

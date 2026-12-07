# Day 48 - DSA Basics: Stack
# 100 Days of Code Challenge
# Stack = LIFO (Last In, First Out)

class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        """Stack ke top par item add karo"""
        self.items.append(item)
        print(f"✅ Pushed: {item}")

    def pop(self):
        """Stack ke top se item nikalo"""
        if self.is_empty():
            print("❌ Stack khaali hai! Pop nahi kar sakte.")
            return None
        item = self.items.pop()
        print(f"⬆️ Popped: {item}")
        return item

    def peek(self):
        """Top wala item dekho (nikale bina)"""
        if self.is_empty():
            print("❌ Stack khaali hai!")
            return None
        print(f"👀 Top par hai: {self.items[-1]}")
        return self.items[-1]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        print(f"📚 Stack: {self.items} <- TOP")

# --- Test karte hain ---
print("===== 📚 STACK DEMO =====")
my_stack = Stack()

my_stack.push(10)
my_stack.push(20)
my_stack.push(30)
my_stack.push(40)
my_stack.display()

my_stack.peek()

my_stack.pop()
my_stack.display()

my_stack.pop()
my_stack.display()

print(f"Stack ka size: {my_stack.size()}")

# --- Real Life Example: Browser History ---
print("\n===== 🌐 BROWSER HISTORY EXAMPLE =====")
history = Stack()

history.push("google.com")
history.push("youtube.com")
history.push("github.com")
history.display()

print("\nBack button dabao:")
history.pop()  # github.com se back
history.peek() # ab youtube.com par ho

# --- Real Life Example: Undo Feature ---
print("\n===== ↩️ UNDO FEATURE EXAMPLE =====")
undo_stack = Stack()

undo_stack.push("Typed: Hello")
undo_stack.push("Typed: World")
undo_stack.push("Deleted: World")
undo_stack.display()

print("\nUndo dabao:")
undo_stack.pop()
undo_stack.display()

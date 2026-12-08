# Day 49 - DSA Basics: Queue
# 100 Days of Code Challenge
# Queue = FIFO (First In, First Out)

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        """Queue ke peeche (end mein) item add karo"""
        self.items.append(item)
        print(f"✅ Enqueued: {item}")

    def dequeue(self):
        """Queue ke aage (front se) item nikalo"""
        if self.is_empty():
            print("❌ Queue khaali hai! Dequeue nahi kar sakte.")
            return None
        item = self.items.pop(0)  # Pehla item nikalo
        print(f"⬅️ Dequeued: {item}")
        return item

    def peek(self):
        """Front wala item dekho (nikale bina)"""
        if self.is_empty():
            print("❌ Queue khaali hai!")
            return None
        print(f"👀 Front par hai: {self.items[0]}")
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def display(self):
        print(f"🚶 Line: FRONT -> {self.items} -> REAR")

# --- Test karte hain ---
print("===== 🚶 QUEUE DEMO =====")
my_queue = Queue()

my_queue.enqueue(10)
my_queue.enqueue(20)
my_queue.enqueue(30)
my_queue.enqueue(40)
my_queue.display()

my_queue.peek()

my_queue.dequeue()
my_queue.display()

my_queue.dequeue()
my_queue.display()

print(f"Queue ka size: {my_queue.size()}")

# --- Real Life Example: Bank ki Line ---
print("\n===== 🏦 BANK KI LINE =====")
bank_line = Queue()

bank_line.enqueue("Sakshi")
bank_line.enqueue("Rahul")
bank_line.enqueue("Priya")
bank_line.enqueue("Amit")
bank_line.display()

print("\nCounter khula, pehla customer jao:")
bank_line.dequeue()  # Sakshi pehle aayi thi, pehle jayegi
bank_line.display()

print("\nAgla customer:")
bank_line.dequeue()  # Rahul
bank_line.display()

# --- Real Life Example: Printer Queue ---
print("\n===== 🖨️ PRINTER QUEUE =====")
printer = Queue()

printer.enqueue("Resume.pdf")
printer.enqueue("Photo.jpg")
printer.enqueue("Notes.docx")
printer.display()

print("\nPrinting start:")
while not printer.is_empty():
    printer.dequeue()
    print("   Print ho gaya!")

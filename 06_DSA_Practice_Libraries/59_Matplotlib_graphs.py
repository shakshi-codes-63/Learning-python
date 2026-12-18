import matplotlib.pyplot as plt

# 1. Data banana
subjects = ['Hindi', 'English', 'Maths', 'Science', 'SST']
marks = [85, 90, 78, 92, 88]

# 2. Bar Graph banana
plt.figure(figsize=(8, 4))
plt.bar(subjects, marks, color='pink')
plt.title('Sakshi ke Marks')
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.show()

# 3. Line Graph banana
plt.figure(figsize=(8, 4))
plt.plot(subjects, marks, marker='o', color='purple')
plt.title('Marks ka Line Graph')
plt.xlabel('Subjects')
plt.ylabel('Marks')
plt.grid(True)
plt.show()

# 4. Pie Chart banana
plt.figure(figsize=(6, 6))
plt.pie(marks, labels=subjects, autopct='%1.1f%%', startangle=90)
plt.title('Marks ka Pie Chart')
plt.show()

print("Day 59 Complete - Graphs ban gaye!")

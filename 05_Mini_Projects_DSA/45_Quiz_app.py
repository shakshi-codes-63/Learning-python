# Day 45 - Project 6: Quiz App
# 100 Days of Code Challenge

questions = [
    {
        "question": "Python ka founder kaun hai?",
        "options": ["A. James Gosling", "B. Guido van Rossum", "C. Dennis Ritchie", "D. Bjarne Stroustrup"],
        "answer": "B"
    },
    {
        "question": "Python mein list banane ke liye konsa bracket use hota hai?",
        "options": ["A. ()", "B. {}", "C. []", "D. <>"],
        "answer": "C"
    },
    {
        "question": "print() function kya karta hai?",
        "options": ["A. Input leta hai", "B. Output dikhata hai", "C. File banata hai", "D. Loop chalata hai"],
        "answer": "B"
    },
    {
        "question": "Python mein comment ke liye konsa symbol use hota hai?",
        "options": ["A. //", "B. /*", "C. #", "D. --"],
        "answer": "C"
    },
    {
        "question": "2 ** 3 ka answer kya hoga?",
        "options": ["A. 6", "B. 5", "C. 9", "D. 8"],
        "answer": "D"
    }
]

score = 0

print("===== 🧠 QUIZ APP =====")
print("Har question ke liye A, B, C ya D choose karo\n")

for i, q in enumerate(questions, start=1):
    print(f"Q{i}. {q['question']}")
    for option in q["options"]:
        print(option)
    
    user_answer = input("Tumhara answer (A/B/C/D): ").upper()
    
    if user_answer == q["answer"]:
        print("✅ Sahi Jawab!\n")
        score += 1
    else:
        print(f"❌ Galat! Sahi jawab tha: {q['answer']}\n")

print("===== 📊 RESULT =====")
print(f"Tumhara Score: {score}/{len(questions)}")

if score == len(questions):
    print("🏆 Perfect! Tum to Python Star ho!")
elif score >= 3:
    print("👍 Bahut Badhiya! Keep it up!")
else:
    print("💪 Koi baat nahi, practice karte raho!")

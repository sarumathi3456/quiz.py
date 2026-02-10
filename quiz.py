
print("===================================")
print("        🌟 SIMPLE QUIZ APP 🌟        ")
print("===================================")
name = input("Enter your name: ")
print("\nWelcome,", name)
print("Let's start the quiz!\n")
score = 0
print("1️⃣ What is the capital of France?")
answer = input("Your answer: ")

if answer.lower() == "paris":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! The correct answer is Paris.\n")
print("2️⃣ What is 10 + 5?")
answer = input("Your answer: ")

if answer == "15":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! The correct answer is 15.\n")
print("3️⃣ Which language is this quiz written in?")
answer = input("Your answer: ")

if answer.lower() == "python":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Wrong! The correct answer is Python.\n")
print("===================================")
print("           🎉 QUIZ DONE 🎉          ")
print("===================================")
print(name, ", your final score is:", score, "/ 3")

if score == 3:
    print("🔥 Perfect score!")
elif score == 2:
    print("👏 Great job!")
else:
    print("💪 Keep practicing!")


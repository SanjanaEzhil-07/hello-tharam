from datetime import date

NAME = "Sanjana E"
TAGLINE = "A curious beginner learning to build things with code."
GOALS = [
    "Write clean and readable Python code",
    "Understand how databases store and retrieve information",
    "Learn how to build a real-world projects using code",
    "Improve my problem-solving and logical thinking skills"
]

today = date.today()
target = date(2026, 12, 5)
days_left = (target - today).days

WIDTH = 56
line = "=" * WIDTH
print(line)
print("INTRODUCTION CARD".center(WIDTH))
print(line)
print(f"Name  : {NAME}")
print(f"About : {TAGLINE}")
print(f"Today : {today.strftime('%d %B %Y')}")
print("Things I want to learn:")
for number, goal in enumerate(GOALS, start=1):
    print(f"  {number}. {goal}")
print(f"Days until 5 December 2026: {days_left}")
print(line)

#This is my project
print("welcome to my first project")
questions = [
    "What is 7 squared?",
    "How many sides does a decagon have?", 
    "What is half of 10?", 
    "Is 10 a natural number?", 
    "How many seconds are in 5 minutes?"
]

options = (
    ("A. 49", "B. 64", "C. 35",),
    ("A. 10", "B. 9",  "C.12"),
    ("A. 10", "B. 8",  "C. 5"),
    ("A. Flase", "B. True", "C. No"), 
    ("A. 300", "B. 200", "C. 450"),
)
answer = ("A", "A" , "C", "B", "A")
number = 0
score = 0
for question in questions:
    print("------------")
    print(question)
    for option in options[number]:
        print(option)
    guess = input("Enter (A, B, C, D): ").upper()
    if answer[number] == guess:
        score += 2
        print("Correct")
    else:
        print("Incorrect")
    

    number += 1    

print("----------")
print("    RESULT   ")    
print(score)
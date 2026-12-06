'''
=== STUDENT PERFORMANCE ANALYSER ===

Enter your Mathematics score: 82
Enter your Physics score: 68
Enter your Chemistry score: 58
Enter your Computer Science score: 91

Your average score is: 74.75

Mathematics: 82% → LOW PRIORITY
Physics: 68% → MEDIUM PRIORITY
Chemistry: 58% → HIGH PRIORITY
Computer Science: 91% → LOW PRIORITY
Your strongest subject is: computer science
Your weakest subject is: chemistry
'''

'''Function to determine the priority based on the score.'''
def get_priority(score):
    if score >= 80:
        return "LOW PRIORITY"
    elif score >= 65:
        return "MEDIUM PRIORITY"
    else:
        return "HIGH PRIORITY"

'''Main program to analyze student performance.'''
print("=== STUDENT PERFORMANCE ANALYSER ===")
print()

while True:
    try:
        math_score = int(input("Enter your Mathematics score: "))
        if 0 <= math_score <= 100:
            break
        else:
            print("Score must be between 0 and 100.")
    except ValueError:
        print("Please enter a whole number.")
    print()

while True:
    try:
        phy_score = int(input("Enter your Physics score: "))
        if 0 <= phy_score <= 100:
            break
        else:
            print("Score must be between 0 and 100.")
    except ValueError:
        print("Please enter a whole number.")
    print()

while True:
    try:
        chem_score = int(input("Enter your Chemistry score: "))
        if 0 <= chem_score <= 100:
            break
        else:
            print("Score must be between 0 and 100.")
    except ValueError:
        print("Please enter a whole number.")
    print()

while True:
    try:
        cs_score = int(input("Enter your Computer Science score: "))
        if 0 <= cs_score <= 100:
            break
        else:
            print("Score must be between 0 and 100.")
    except ValueError:
        print("Please enter a whole number.")
    print()

Subjects = [math_score, phy_score, chem_score, cs_score]
Subject_Names = ["Mathematics", "Physics", "Chemistry", "Computer Science"]
avg_score = round((math_score+phy_score+cs_score+chem_score)/4,2)
print ("Your average score is:" ,avg_score)

Strongest_Subject = 0
highest_score = Subjects[0]
for i in range(0,len(Subjects)):
    if Subjects[i] > highest_score:
        highest_score = Subjects[i]
        Strongest_Subject = i

Weakest_Subject = 0
lowest_score = Subjects[0]
for i in range(0,len(Subjects)):
    if Subjects[i] < lowest_score:
        lowest_score = Subjects[i]
        Weakest_Subject = i

math_priority = get_priority(math_score)
phy_priority = get_priority(phy_score)
chem_priority = get_priority(chem_score)
cs_priority = get_priority(cs_score)
print()
print("Mathematics:", math_score,"%","--->", math_priority)
print("Physics:", phy_score,"%","--->", phy_priority)
print("Chemistry:", chem_score,"%","--->", chem_priority)
print("Computer Science:", cs_score,"%","--->", cs_priority)
print("Your strongest subject is:", Subject_Names[Strongest_Subject])
print("Your weakest subject is:", Subject_Names[Weakest_Subject])
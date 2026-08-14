'''=== STUDENT PERFORMANCE ANALYZER ===

Enter your Mathematics score: 82
Enter your Physics score: 67
Enter your Computer Science score: 91

Your average score is: 80.0

Mathematics: 82% → LOW PRIORITY
Physics: 67% → MEDIUM PRIORITY
Computer Science: 91% → LOW PRIORITY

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
print("=== STUDENT PERFORMANCE ANALYZER ===")
print()
math_score = int(input("Enter your Mathematics score: "))
phy_score = int(input("Enter your Physics score: "))
cs_score = int(input("Enter your Computer Science score: "))
print()
avg_score = round((math_score+phy_score+cs_score)/3,2)
print ("Your average score is:" ,avg_score)

math_priority = get_priority(math_score)
phy_priority = get_priority(phy_score)
cs_priority = get_priority(cs_score)
print()
print("Mathematics:", math_score,"%","--->", math_priority)
print("Physics:", phy_score,"%","--->", phy_priority)
print("Computer Science:", cs_score,"%","--->", cs_priority)
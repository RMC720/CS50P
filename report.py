name=" ".join(input("What is your full name? ").split()).title()
mathscore=float(input("What is your math score? "))
if 0> mathscore or mathscore > 100:
    print("Invalid score, please enter a score between 0 and 100.")
engscore=float(input("What is your English score? "))
if 0> engscore or engscore > 100:
    print("Invalid score, please enter a score between 0 and 100.")
sciscore=float(input("What is your science score? "))
if 0> sciscore or sciscore > 100:
    print("Invalid score, please enter a score between 0 and 100.")
avgscore=(mathscore+engscore+sciscore)/3

#Grades and remarks
if 90 <= avgscore <= 100:
    grade="A"
    remark="Excellent!"
elif 80 <= avgscore < 90:
    grade="B"
    remark="Good Performance!"
elif 70 <= avgscore < 80:
    grade="C"
    remark = "Average performance."
elif 60 <= avgscore < 70:
    grade="D"
    remark="Needs improvement."
else:
    grade="F"
    remark = "Please see your teacher." 

#Final output
print(f"Student:{name}")
print(f"Average Score:{avgscore:.1f}")
print(f"Grade:{grade}")
print(f"Remark:{remark}")
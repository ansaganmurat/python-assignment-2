#Task C1
#Input
name = input("Enter student name: ")
m = float(input("Enter Math grade: "))
ph = float(input("Enter Physics grade: "))
p = float(input("Enter Python grade: "))

#Calculation and Logic operators
average = (m + ph + p) / 3

if average >= 90:
    letter_grade = 'A'
elif average >= 75:
    letter_grade = 'B'
elif average >= 60:
    letter_grade = 'C'
elif average >= 50:
    letter_grade = 'D'
else:
    letter_grade = 'F'

if average >= 90 and m >= 70 and ph >= 70 and p >= 70:
    scholarship = 'True'
else:
    scholarship = 'False'

#Output
print("=" * 30)
print("Student: " + name)
print(f"Math : {m}")
print(f"Physics : {ph}")
print(f"Python : {p}")
print("-" * 30)
print(f"Average : {round(average, 2)}")
print("Letter grade: " + letter_grade)
print("Scholarship: " + scholarship)
print("=" * 30)

#Task C2 For loop
grades = [m, ph, p]
subjects =['Math', 'Physics', 'Python']

for i in range(len(subjects)):
    grade = grades[i]
    subject = subjects[i]

    if grade >= 90:
        comment = 'Excellent'
    elif grade >= 75:
        comment = 'Good'
    elif grade >= 60:
        comment = 'Satisfactory'
    else:
        comment = 'Fail'

    print(f"{subject} : {grade} -> {comment}")


#Task C3 Strings
print("-" * 30)
print(f"Name uppercase : {name.upper()}")
print(f"Name lowercase : {name.lower()}")
print(f"Name lenght : {len(name)}")
print(f"Maked name :  {name.replace(name[0], '*', 1)}")
print("=" * 30)


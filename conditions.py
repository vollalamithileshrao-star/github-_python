#conditional statements :conditional statements allow your program to make decision
#they check a condition (true/false)and run code based opn that
age = 18
if age>17:
    print("ue eligible for vote")
else:
    print("ur not eligible for vote")

#important(grades)
marks = 87
if marks>=90:
    print("grade:A+")
elif marks>=75:
    print("grade:A")
elif marks>=60:
    print("grade:c")

a = int(input("enter a number a :"))
b = int(input("enter a nmbetr b:"))
c = int(input ("enter anmbern c :"))
if a > b and a>c:
    print("enter a is greater than b and c")
elif b>a and b>c:
    print("b is grester than a and c")
else:
    print("c is greater is greater than a and b")

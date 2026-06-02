#loop = A loop repeats a block of code multiplr times until a condition becomes false
#two main loops in python:
#for loop - repeat  for a known  numbers of times
#while loop-repeat until condition becomes false

for i in range(1,11):
    print(i)
#logic:range(1,11) - 1 nundi 10 varaku tisukuntundhi

#sumof first 10numbers
total = 0
for i in range(1,11):
    total+=i
print(total)
#logic: total = previous total + current number

#PRINT EVEN NUMBERS 1-50
for i in range(1,51):#strt 1 to end at 50
    if i %2 ==0:
        print(i)
        
#REVERSE COUNTING 10-1
for i in range (10,0,-1):
    print(i)
#logic:strting=10,ending=1,step=-1(backwards loops)

#MULTIPLICATION TABLE
n=7
for i in range(1,11):
    print(n,"x",i,"=",n*i)

#while loop 
i=1
while i <=5:
    print("hi",i)
    i+=1
#ODD NUMBERS BETWEEN 1 TO 100
for i in range(1,101):
    if i % 2 !=0:
        print(i)
for i in range(1,51):
    total=0
    if i %2==0:
        total+=i
        print(total)
#FACTORIAL NUMBER OF NUMBER N
n = int(input("enter a number :"))
fact = 1
for i in range (1,n+1):
    fact*=i
    print(fact)
    





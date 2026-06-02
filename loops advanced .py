for i in range (2,11,2):
    print(i)
    #print multiples of 5 
for i in range(5,51,5):
  print(i)

for i in range(1,6):
    square=i**2
    print(square)
#5 table
for i in range(1,11):
   print(5 ,"x",i,"=",5*i)

#digit based problem
#### %- remainder,//-quotient(remove decimal)
#why we u se ? 
#number = 1234
# 1234%10-4
#1234//10-123(last digit remove cheyali annte)

num=123
while num > 0 :
   print(num%10) # last digit
   num= num//10
num = 987
while num >0:
   print(num%10)
   num=num//10
#count
num = 4567
count=0
while num>0:
   count+=1
   num = num //10
   print(count)
num=4567
sum=0
while num>0:
   sum+=num%10
   print(sum)
   num=num//1


#operators are special symbols that performs operation on vaslue
#arithmetic operator
a = 7
b = 3
print(a+b)#addition
print(a-b)#subtraction
print(a*b)#multiplication
print(a/b)#division
print(a//b)#floor division
print(a%b)#modulus (remainder0
print(a**b)#exponent (power)

#assignment
x = 5
x+=2
x*=3

#comparsion
print(5==5)#true
print(5!=2)#true
print(3>7)#true

#logical
a = True
b = False
print(a and b)#false
print(a or b)#true
print(not a)

#bitwise operator
#number ni binary form lo convert chestaru
#&and both bits 1 unte- output 1
#example: 5-101,3-011
print(5&3)
#or(atleast 1 bite = 1 unte - output)
print(5|3)
#XOR: (bits different ayithey 1)
print(5^3)
#NOT~(every bit flip avutundhi)
#~x = x+1
print(1<<3)
print(16>>2)


#membership identity:used to check if a value exists inside a collection(string,list,tuple)
print('a'in 'apple')#true
print('z'in'apple')#false

nums = [10,20,30]
print(20 in nums)#true
print(40 not in nums)#true
#beginning level
a = int(input("enter first number:"))
b = int(input("enter second number:"))
print("sum=",a+b)
print("difference=",a-b)
print("division=",a/b)
print("floor division=",a//b)
print("remainder=",a%b)
print("power=",a**b)
#type conversion means converting one data type into another type ex:string-int
#why do we use type transformation?
#because computer won<t do mixing types like human.ex:"10"- looks like number but actually text
#example
a = "25"
b = int(a)
print(b)

#legend level
x = 8.99
y = int(x)
z = str(y)
print(x,y,z)

x = "100"
y = int(x)
print(y)

a = 9.87
b = int(a)
print(b)


a = 45
b =str(a)
print(b)

a =10.5
b = float(a)
print(b)

a = "5"
b = int(a)
c = b +10
print(c)
#possible transformation
#which data types can be convertyed into another type weithout error ,and which conversion will  give an errror
#"10"-int, "10.5"-float,10-str,10.5-int,5-float

x = "123"
y = int(x)
print(y)

a = "55.9"
b = float(a)
c = int(b)
print(a,b,c)

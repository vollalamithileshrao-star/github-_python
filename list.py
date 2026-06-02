num = [1,2,3,4,5,6]
# remove duplicates
l = list (set(num))
#count even numbers
count=0
for i in num:
    if i%2==0:
        count+=1
print(count)
print(l)
#array is collection of same type data items stored in continous memory.(continous:side side no gaps)
#use of array is to store to multiple values in a single variable efficiently
import array
arr =array. array('i',[10,20,30,40,50])
print("original array:",arr)
#acessing elements
print("first element:",arr[0])
print("last element:",arr[-1])
#3.inserting an elements
arr.insert(2,25)#index 2 lo 25insert
print("insertion array:",arr)
#4.append
arr.append(60)#;ast lo add chestaru
print("appending :",arr)
#removing an element
arr.remove(30)
print("after removing30:",arr)
#6pop
arr.pop()
print("pop;",arr)
#updating a element
arr[1]=99
print("after uodating;",arr)
#8.traversing array
print("traversing array:",end="")
for num in arr:
    print(num,end="")

###numpy array
import numpy as np 
arr = np.array('i',[10,20,30,40,50])
print("original array:",arr)
print("after adding 5:",arr+5)
print("after subtraction 3:",arr-3)
print("after multlyiplying:,",arr*3)
print("after dividing by 10:",arr/10)
print("array type:",type(arr))
#new
print("datatpe:",arr.dtype)
print("array shape:",arr.shape)
print("array size:",arr.size)
      










      
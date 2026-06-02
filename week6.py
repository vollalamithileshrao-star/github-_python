student = {"name":"mithilesh","age":18,"college":"mallareddy"}
key = input("enter akey:")
if key in student:
    print("key is there:",student[key])
else:
    value = input("keys is not found,enter avalue to add:")
    student[key]= value
    print("new key added!")
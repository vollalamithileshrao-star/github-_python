
def sum_list(num):
    sum=0
    for i in num:
        sum+=i
    return sum
num=[1,2,3,4,6]
print(sum_list(num))

def largest_in_list(nums):

    largest = nums[0]

    for i in nums:

        if i > largest:
            largest = i

    return largest
num=[1,2,3,45,6,728]
print(largest_in_list(num))          
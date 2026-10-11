from loguru import logger

# set_variable = {1,2,3,32,4,2,3}

# print(set_variable)

# for number in set_variable:
#     print(number)

set_variable = {1,2,7,8,4,12}
new_set_variable = {2,4,6,5,15}

print(set_variable.union(new_set_variable))
print(set_variable.intersection(new_set_variable))
print(set_variable.isdisjoint(new_set_variable))
set_variable.add(65)
print(set_variable)
# set_variable.clear()

# set_variable.remove(2)

set_variable.update(new_set_variable)
print(set_variable)

#Q1. Given two lists, find the missing and additional values in both the lists
list1 = [1,2,3,4,5,6]
list2 = [4,5,6,7,8]

# output: missing values in list1=[8,7]
#         additional values in list1 = [1,2,3]
#         missing values in list2 = [1,2,3]
#         additional values in list2= [7,8]

print("Missing values in list1=",list(set(list2)-set(list1)))
print("Additional values in list1=",list(set(list1)-set(list2)))
print("Missing values in list2=",list(set(list1)-set(list2)))
print("Additional values in list2=",list(set(list2)-set(list1)))

# Q2. given three arrays, we have to find common elements in three
# sorted lists using sets

arr1=[1,5,10,20,40,80]
arr2=[6,7,20,80,100]
arr3=[3,4,15,20,30,70,80,120]

set1=set(arr1)
set2=set(arr2)
set3=set(arr3)

set1_diff_set2 = set1.intersection(set2)
final_diff = set3.intersection(set1_diff_set2)

print(list(final_diff))


#2nd method using iteration
final_diff=[]
for i in range(len(arr1)):
    if arr1[i] in arr2 and arr3:  #check if ele in arr1 is present in arr2 and arr3
        final_diff.append(arr1[i])

print(final_diff)    


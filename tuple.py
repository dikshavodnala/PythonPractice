from loguru import logger
import math

test_tuple = (1,2,45,2,65,32,"True","Diksha",True)

# print(type(test_tuple))

logger.info(test_tuple[4:7])

if 1 in test_tuple:
    logger.info("the value is present")

print(test_tuple.count(2))

print(test_tuple.index(2))


#Tuple Questions
# 1. Write a program to return entire element as a tuple which can
# have a list in the tuple inputs
# Example:-
# Input: test_tuple=([5,6],[6,7,8,9],[3])
# Output: (5,6,6,7,8,9,3)
# Also talk about the time and space complexity

#converting each list into tuple and then adding each tuple to final tuple
test_tuple=([5,6],[6,7,8,9],[3])
result = ()
for list in test_tuple:
    new_tuple = tuple(list)
    result = result+ new_tuple
print(result)

#creating a list and adding all elements to a list and then converting final list into a tuple
result=[]
for list in test_tuple:
   result=result+list

print(tuple(result))


#time complexity and space complexity of above program is O(N)

# 2. Write a program to return a tuple which is exponential
# of given two tuples as an input
# Example:
# Input: tuple1=(10,2,3,5)
#        tuple1=(3,6,4,3)
# Output: (1000,64,81,125)

tuple1=(10,2,3,5)
tuple2=(3,6,4,3)
final_tuple=()
for i in range(len(tuple1)):
    final_tuple=final_tuple+(math.pow(tuple1[i],tuple2[i]),)

print(final_tuple)



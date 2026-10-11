from loguru import logger

labour_names = ["Ramesh","Mahesh","Mithilesh","Suresh"]

# for name in labour_names:
#     logger.info(name)

# for i  in range(len(labour_names)):
#     logger.info(f"Labour{i+1} name is {labour_names[i]}")


for i in range(5):
    print((i+1)*"*")


#even numbers
for i in range(1,101):
    if i%2==0:
        print(i)


for i in range(5):
    print((5-i)*"*")

for i in reversed(range(6)):
    print(i*"*")

paragraph = """ Ralph Kimball founded the Kimball Group. Since the mid-1980s, he has been the 
data warehouse and business intelligence industry’s thought leader on the dimen
sional approach. He has educated tens of thousands of IT professionals. The Toolkit 
books written by Ralph and his colleagues have been the industry’s best sellers 
since 1996. Prior to working at Metaphor and founding Red Brick Systems, Ralph 
coinvented the Star workstation, the fi rst commercial product with windows, icons, 
and a mouse, at Xerox’s Palo Alto Research Center (PARC). Ralph has a PhD in 
electrical engineering from Stanford University """

count = 0 
paragraph = paragraph.lower().split(" ")
for letter in paragraph:
    if letter=="the":
        count = count+1
    else:
        continue

print(count)



list = [5,18,77,108,930]
no_to_insert = 100
index = 0
for number in list:
    if number>no_to_insert:
        index=index
        break
    else:
        index += 1


if index==len(list)-1:
    list.append(no_to_insert)
elif index==0:
    list.insert(0,no_to_insert)
else:
    list.append(None)
    for i in range(len(list)-1,index,-1):
        list[i]=list[i-1]
    list[index]=no_to_insert

print(list)

from loguru import logger

name = "Diksha Vodnala"

counter = 0
for char in name:
    print(counter,char)
    counter+=1

print(name[:7])

print(name.capitalize())

print(name.endswith("A"))

name.islower()
name.lower()

name.replace("Diksha","Shreya")

name.swapcase()

name="Manish ram mohan soham"
name=name.split(" ")
print(name)


# Q1. swap the case of the string without using swapcase
# inbuilt method for string

input = "Programming Aasan Hai"

print(input.swapcase())
final_string = ""
for char in input:
    if char.islower():
        final_string+=char.upper()
    elif char.isupper():
        final_string+=char.lower()
    else:
        final_string+=" "
print(final_string)

# Q2. Print the list of all unique ip addresses?

input =[
"/region//us-east-a/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.2/file_path//usr/bin/test1.csv",
"/region//us-east-b/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.156.2/file_path/teams/bin/test1.csv",
"/region//us-east-c/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.151.2/file_path/teams/bin/test1.csv",
"/region/japan/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.22/file_path/data/bin/test1.csv",
"/region/india/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.167.2/file_path//usr/bin/test1.csv",
"/region//us-east-a/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.179.28/file_path//usr/bin/test1.csv",
"/region//us-east-b/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.155.31/file_path/worklog/bin/test1.csv",
"/region//us-east-c/north/resource/vminsatnce/subsid/ae-456-df/server/10.168.151.2/file_path//tmp/bin/test1.csv"
]

# Output:- ["10.168.155.2","10.168.156.2","10.168.151.2"
#            "10.168.155.22","10.168.167.2",
#            "10.168.179.28","10.168.155.31" ]
        
part=[]
for address in input:
    ip= address.split("server/")[1].split("/file_path")[0]
    print(ip)
    if ip not in part:
        part.append(ip)

print(part)

email = "dikshavodnala11@gmail.com"
email=email.split("@")
print(email)
first=email[0]
#OUTPUT
#d*************1@gmail.com
converted_email = ""
for i in range(len(first)):
    if i==0 or i==len(first)-1:
        converted_email+=first[i]
    else:
        converted_email+="*"

converted_email+=email[1]
# print(email)
print(converted_email)
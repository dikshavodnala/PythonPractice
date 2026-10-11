#reading file
# f = open('myfile.txt','r')
# # print(f)

# text = f.read()
# print(text)
# f.close()


#writing a file
# f = open('myfile.txt','a')
# f.write('Hello world!')
# f.close()

# with open('myfile.txt','a') as f:
#     f.write("hey i am inside a file")



#reading multiple lines
# f = open('myfile.txt','r')
# i=0
# while True:
#     i+=1

#     line = f.readline()

#     if not line:
#         break
#     print(line)
#     m1=int(line.split(",")[0])
#     m2=int(line.split(",")[1])
#     m3=int(line.split(",")[2])

#     print(f"Marks of student {i} in maths is:{m1}")
#     print(f"Marks of student {i} in science is:{m2}")
#     print(f"Marks of student {i} in history is:{m3}")
    
    
# f=open('myfile.txt','a')
# lines = ['line 1\n','line 2\n','line 3\n']
# f.writelines(lines)
# f.close()



f=open('myfile.txt','a')
lines=['line 1','line 2','line 3']
for line in lines:
    f.write(line+'\n')
f.close()


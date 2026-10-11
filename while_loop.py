from loguru import logger

labour_names = ["Ramesh","Mahesh","Mithilesh","Suresh"]

name_iter = 0

while (name_iter<len(labour_names)):
    print(labour_names[name_iter])
    name_iter=name_iter+1




num1 = int(input("enter 1st number:"))
oper = input("enter operator (+,-,/,%,=):")
result = num1

while oper!="=":
    num2 = int(input("enter next number:"))

    if oper=="+":
        result+=num2
    elif oper=="-":
        result-=num2
    elif oper=="%":
        result%=num2
    elif oper=="/":
        if num2 == 0:
            print("division not possible")
        else:
            result/=num2

    oper = input("enter operator (+,-,/,%,=):")
    
print("Final result:",result)

    
    

 
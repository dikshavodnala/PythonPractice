class Student:
    def __init__(self,name,rollno,age):
        self.name=name
        self._rollno=rollno
        self.__age=age
    
    def get_age(self):
        return self.__age
    
    def set_age(self,age):
        if age>35:
            print("Invalid age given..Age should be less than 35.")
        else:
            self.__age=age

    def __display(self):
        print(f"Hi myself {self.name},{self.__age} years old with rollno {self._rollno} from Student class")

    def displayPrivateData(self): #we can access private method using in public method
        self.__display()

class Branch(Student):
    def show(self):
        print(f"My rollno is {self._rollno}")

s1 =Student("Rahul",23,18)
print(s1.get_age())
s1.set_age(34)
print(s1.get_age())

#accessing private method using public method
# s1.displayPrivateData() 

# #accessing private method using name mangling
# s1._Student__display()

# #accessing private variable using name mangling
# print(s1._Student__age)

# s1._Student__age=90
# s1._Student__display()

#Accessing private data using getters and setters

#public
class Student:
    def __init__(self,name):
        self.name = name

    def display(self):
        print(f"Hi myself {self.name} from Student class")

s1 = Student("Rahul")
print(s1.name)
s1.display()


#protected
class Student1:
    def __init__(self,name,rollno,age):
        self.name = name  #public instance variable
        self._rollno = rollno  #protected instance variable
        self.__age = age   #private 
    def __display(self):
        print(f"Hi myself {self.name},age is {self.__age} with roll no {self._rollno} from Student class")

    def displayPrivateData(self):
        self.__display()

#sub-class
class Branch(Student1):
    pass

# b1=Branch("Diksha",4)
# print(b1.name)
# print(b1._rollno)  #we can access protected variable also outside the parent and child class, 
#   #but it is the responsibility of a good programmer to not to access those variables
# b1.display()

# s1 = Student1("Raj",23)
# s1.name="Rohit"
# s1._rollno = 45
# s1.display()

s2 = Student1("Raj",23,22)
# print(s2.__age)  #will raise an error


#access private methods using public methods
s2.displayPrivateData()

#to access private variables using name mangling
print(dir(s2))
print(s2._Student1__age)
s2._Student1__display()
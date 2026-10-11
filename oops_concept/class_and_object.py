from loguru import logger
# import mysql.connector

class Person:
    def __init__(self,first_name,last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.email=self.first_name+"."+self.last_name+"@gmail.com"

    def print_details(self):
        return f"Your first name is set as {self.first_name} and last name as {self.last_name}"

class Labour1(Person):
    def __init__(self, first_name, last_name,wage):
        super().__init__(first_name, last_name)
        self.wage=wage

    def print_details(self):
        return f"Your first name is set as {self.first_name} and last name as {self.last_name} and total wage is {self.wage}"

    
# class Mistri(Labour1,Person): #multiple inheritance
class Mistri(Labour1):
    def __init__(self, first_name, last_name, wage,skill):
        super().__init__(first_name, last_name, wage)
        self.skill=skill

    def print_details(self):
        return f"Your first name is set as {self.first_name} and last name as {self.last_name} and total wage is {self.wage}"


class Labour:
    total_count=0 #count no of labours- class variable
    def __init__(self, first_name,last_name,wage):
        self.first_name = first_name
        self.last_name = last_name
        self.wage = wage
        Labour.total_count +=1

    def save_to_databse(self):
        # print(self.__wage)
        # pass
        # db_connection.save()

        query = "SELECT id from labours where lower(first_name)=%s and lower(last_name)=%s"
        result = self.crud.read_from_mysql(query,(self.first_name,self.last_name))

        # 1. check if user is present in table
        if result:
            logger.info(f"Labour already exists with ID:{result[0][0]}")
            return result[0][0]
        
        # 2.if yes then skip saving
    
        # 3.insert into query and write

    def login(self):
        pass

    @classmethod
    def total_no_of_labours(cls):
        return Labour.total_count
    
    @staticmethod
    def is_valid_wage(your_wage):
        if your_wage<=200:
            logger.info("Ask for a fair wages")
        else:
            logger.info("Your wage is more than minimum specified")

#parent 
person1=Person("Joey","Tribianni")
logger.info(person1.print_details())
logger.info(person1.email)

#inheritance
obj = Labour1("Manish","Kumar",500) 
# logger.info(obj.first_name)
# logger.info(obj.last_name)
logger.info(obj.print_details())
print(help(obj))

obj1 = Mistri("Manish","Kumar",500,"Plumbing") 


# labour1 = Labour("Diksha","Vodnala",400)
# # # print(labour1.__wage)
# labour2 = Labour("Shreya","Vodnala",300)

# print(Labour.total_count)

# logger.info(Labour.total_no_of_labours()) #calling class method
# logger.info(Labour.is_valid_wage(400)) #calling static method, does not depend on object


# first_name = "Diksha"
# last_name = "Vodnala"
# email = "abc@gmail.com"
# phone= "1234567890"

# def save_user_email_to_db(first_name,last_name,email,phone):
#     connection = mysql.connector.connect(host="localhost",
#                                      user="root",
#                                      password="diksha11",
#                                      database="home_builder")



#     cursor = connection.cursor()
#     cursor.execute(query)
#     result = cursor.fetchall()
#     # logger.info(f"{result}")
#     return result

# class User:
#     def __init__(self,ip,phone_details,location):
#         self.ip = ip
#         self.phone_details = phone_details
#         self.location = location
#         # self.db = save_user_email_to_db()

#     def signup(self):
#         pass

#     def login(self):
#         pass

#     def profile_update(self):
#         pass

    

# user1 = User("172.0.0.1","Android","Mumbai")
# print(user1)  #location at which obj is stored
# print(user1.__dict__)  #gives the data in dictionary format
# print(dir(user1))  #gives pre-defined methods and user defined variables and methods
# user2 = User("172.0.0.2","iPhone","Pune")
from loguru import logger
# import mysql.connector
from src.main.databases.mysql_connector import MySqlConnection,MySQLCRUDOperation
import configparser
from src.main.databases.mysql_connector import *
from src.main.encrypt_decrypt.encryption import decrypt
from datetime import datetime

class Person:
    def __init__(self,first_name,last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.email=self.first_name+"."+self.last_name+"@gmail.com"

    def print_details(self):
        return f"Your first name is set as {self.first_name} and last name as {self.last_name}"

class Labour(Person):
    total_count=0 #count no of labours- class variable
    def __init__(self, first_name,last_name,wage,role,crud):
        super().__init__(first_name,last_name)
        self.wage = wage
        self.role=role
        self.crud=crud #this is created for __save_to_database method
        # self.__save_to_database(self.crud) #here user cannot access this method outside the class
        Labour.total_count +=1
        self.id = self.__save_to_database(self.crud)

    # def __save_to_database(self,crud):
    def __save_to_database(self,crud):
        # print(self.__wage)
        # pass
        # db_connection.save()

        query = f"SELECT id from labours where lower(first_name)='{self.first_name}' and lower(last_name)='{self.last_name}'"

        #here read_from_mysql is imported from other module(package)
        #to access read_from_mysql we need objects of MySqlConnection,MySQLCRUDOperation
        result = crud.read_from_mysql(query)
 
        # 1. check if user is present in table
        if result:
            logger.info(f"Labour already exists with ID:{result[0][0]}")
            return result[0][0]
    
        
        # 3.insert into query and write
        insert_query = f"""
            insert into labours(first_name,last_name,wage,role,email)
            values ('{self.first_name}','{self.last_name}',{self.wage},'{self.role}','{self.email}')
        """
        
        crud.insert_into_mysql(insert_query)

        result = crud.read_from_mysql(query)
        logger.info(result)
        logger.info(result[0][0])
        logger.info(f"New labour added with ID:{result[0][0]}")
        return result[0][0]

    @staticmethod
    def login_and_logout(crud,id=None,first_name=None,last_name=None):
        if id is None:
            if first_name is None or last_name is None:
                logger.error("Please provide either id or first name and last name")
                return
            
            query = f"""
                   select id from labours
                   where lower(first_name) = '{first_name.lower()}'
                   and lower(last_name) = '{last_name.lower()}'
                  """
            try:
                result = crud.read_from_mysql(query)
                id = result[0][0]
                logger.info(f"Id from labours table {result[0][0]}")
            except IndexError:
                logger.error("Please register yourself. No entry found")
            except Exception as e:
                logger.error("Got error{e}")

        
        current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        current_date = datetime.now().strftime('%Y-%m-%d')

        check_query = f"""
                select id, start_time, end_time from attendance
                where labour_id = {id} and DATE(start_time)='{current_date}'
                """

        result=crud.read_from_mysql(check_query)
        logger.info(f"Data from labours table {result}")

        if len(result)==0:
            insert_query = f"""
              insert into attendance(labour_id,start_time)
              values ({id},'{current_time}')
            """
            crud.insert_into_mysql(insert_query)
            logger.info(f"Labour {id} logged in at {current_time}")
        else:
            id = result[0][0]
            update_query = f"""
                 update attendance set end_time='{current_time}'
                 where id={id}
            """
            crud.insert_into_mysql(update_query)
            logger.info(f"Labour {id} logged out at {current_time}")


class Mistri(Labour):
    def __init__(self, first_name, last_name, wage, role, skill,crud):
        super().__init__(first_name, last_name, wage, role, crud)
        self.skill = skill
        self.__save_to_skill_table()
    
    def __save_to_skill_table(self):
        insert_query = f"""insert into skills(labour_id,skill)
        values ({self.id},'{self.skill}')"""

        self.crud.insert_into_mysql(insert_query)



# config = configparser.ConfigParser()
# config.read(r"C:\Users\Diksha Vodnala\Desktop\Data_Engineering\src\resources\config_file.ini")
# # config.set("mysql_database","password",decrypt(config["mysql_database"]["password"]))
# print(config.sections())

# mysql_db_conn_obj = MySqlConnection(config)
# mysql_db_conn_obj.connect()
# crud = MySQLCRUDOperation(mysql_db_conn_obj.connection)


# labour1 = Labour("Diksha","Vodnala",400,"Labour",crud)
# # labour1.save_to_database(crud)
# # # print(labour1.__wage)
# labour2 = Labour("Shreya","Vodnala",300,"Mistri",crud)
# # labour2.save_to_database(crud)

# labour4 = Labour("Ross","Geller",350,"Mistri",crud)
# # labour3.save_to_database(crud)
# # print(Labour.total_count)







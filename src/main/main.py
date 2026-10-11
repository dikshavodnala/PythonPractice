from src.main.databases.mysql_connector import *
import configparser #module
from src.main.labours.labour_class import Labour
from src.main.labours.inheritance_labour_class import Labour,Person,Mistri
config = configparser.ConfigParser()
config.read(r"C:\Users\Diksha Vodnala\Desktop\Data_Engineering\src\resources\config_file.ini")
print(config.sections())


def main():
   # mysql_db_connection = MySqlConnection(config)
   # mysql_db_connection.connect()

   # crud_operation_obj = MySQLCRUDOperation(mysql_db_connection.connection)
   # final_result = crud_operation_obj.read_from_mysql("select * from labours_table")
   # logger.info(f"{final_result}")


   # mysql_db_connection.close()

   mysql_db_conn_obj = MySqlConnection(config)
   mysql_db_conn_obj.connect()
   crud = MySQLCRUDOperation(mysql_db_conn_obj.connection)
   mistri_obj = Mistri("Pritam","Sinha",1200,"mistri","Plumbing,Painter",crud)

   # Labour.login_and_logout(crud,first_name="Shreya",last_name="Vodnala")


   # labour1 = Labour("Ram","Singh",500,"Labour",crud)
   # labour1.save_to_database(crud)
   # # print(labour1.__wage)
   # labour2 = Labour("Shreya","Vodnala",300,"Mistri",crud)
   # # labour2.save_to_database(crud)

   # labour4 = Labour("Ross","Geller",350,"Mistri",crud)
   # labour3.save_to_database(crud)
   # print(Labour.total_count)

if __name__=="__main__":
    main()

    
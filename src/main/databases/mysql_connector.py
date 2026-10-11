from loguru import logger
import mysql.connector
from src.main.encrypt_decrypt.encryption import decrypt #import decrypt function


class MySqlConnection:
    def __init__(self,config):
        self.config = config
        self.connection = None

    def connect(self):
        try:
            self.connection = mysql.connector.connect(host=self.config["mysql_database"]["host"],
                                user=self.config["mysql_database"]["user"],
                                password= decrypt(self.config["mysql_database"]["password"]),
                                database=self.config["mysql_database"]["database"])
            logger.info("Mysql connection successful")

        except Exception as e:
            logger.error(f"Error occured:{e}")
            raise e
        
    def close(self):
        if self.connection.is_connected():
            self.connection.close()
            logger.info("MySQL connection closed")


class MySQLCRUDOperation:
    def __init__(self,mysql_connection):
        self.connection = mysql_connection

    def read_from_mysql(self,query):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query)
            result = cursor.fetchall()
            logger.info(f"{result}")
            return result
        except Exception as e:
            logger.info(f"Error occured in mysql query run {e}")
            # raise e
        finally:
            if cursor:
                cursor.close()
                logger.info("cursor closed")
    
    def insert_into_mysql(self,query):
        try:
            cursor = self.connection.cursor()
            cursor.execute(query)
            result = cursor.fetchall()
            # logger.info(f"{result}")
            return result
        except Exception as e:
            logger.info(f"Error occured in mysql query run {e}")
            # raise e
        finally:
            self.connection.commit()




        
# def read_from_mysql(config,query):
#     try:
#         connection = mysql.connector.connect(host=config["mysql_database"]["host"],
#                             user=config["mysql_database"]["user"],
#                             password= decrypt(config["mysql_database"]["password"]),
#                             database=config["mysql_database"]["database"])


#         cursor = connection.cursor()
#         cursor.execute(query)
#         result = cursor.fetchall()
#         # logger.info(f"{result}")
#         return result
#     except Exception as e:
#         logger.info(f"Error occured in mysql DB {e}")
        # raise e
    
    # finally:
    #     connection.close()
    #     cursor.close()
    #     logger.info("Connection and cursor closed")

# from loguru import logger
# import mysql.connector
# from src.main.encrypt_decrypt.encryption import decrypt


# def read_from_mysql(config, query):

#     connection = None
#     cursor = None

#     try:
#         logger.info("Trying to connect to MySQL...")

#         connection = mysql.connector.connect(
#             host=config["mysql_database"]["host"],
#             user=config["mysql_database"]["user"],
#             password=decrypt(config["mysql_database"]["password"]),
#             database=config["mysql_database"]["database"]
#         )

#         logger.info("Connection successful. Executing query...")

#         cursor = connection.cursor()
#         cursor.execute(query)
#         result = cursor.fetchall()
#         return result

#     except Exception as e:
#         logger.error(f"❌ Actual MySQL error: {str(e)}")
#         return None

#     finally:
#         if cursor:
#             cursor.close()
#         if connection:
#             connection.close()
#         logger.info("Connection and cursor closed.")

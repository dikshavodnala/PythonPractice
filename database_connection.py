from loguru import logger

import mysql.connector

connection = mysql.connector.connect(host="localhost",
                                     user="root",
                                     password="diksha11",
                                     database="home_builder")

logger.info(f"{connection}")

cursor = connection.cursor()
# cursor.execute("select name,wages from labours_table")

# insert_query = "INSERT INTO labours_table (name, role, wages) VALUES (%s, %s, %s)"   
# cursor.execute(insert_query, ('Rahul', 'labour', 700))

delete_query = "delete from labours_table where id=9" 
cursor.execute(delete_query) 

connection.commit()  #after applying insert query we have to commit 
# logger.info("entry done")

connection.close()
cursor.close()
# result = cursor.fetchall()

# logger.info(f"{result}")
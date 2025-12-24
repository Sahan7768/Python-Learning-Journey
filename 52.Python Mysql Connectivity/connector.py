
#NEED to type cmd and install mysql-connector-python in using(pip install mysql-connector-python)
#NEED to type cmd and install environment module using (pip install python-dotenv)

# 01 run
query = "CREATE TABLE users (name VARCHAR(20), age INT);"

# 02 run
# query = "INSERT INTO users VALUES ('kamal',20),('sahan',24),('saman', 30);"

# 03 run
# query = "SELECT * FROM users;"

import mysql.connector
import os
from dotenv import load-dotenv

# print(os.getenv("DB_USERNAME"))
# print(os.getenv("DB_PASSWORD"))


try:
    connection = mysql.connector.connect(
        host='localhost',
        database='connector',
        user='Kavindu03', 
        password='Kavindu@03'
    )
    
    cursor = connection.cursor()
    cursor.execute(query)
    #we have this for entered data into the table
    connection.commit()
    
    #we have this for get data from database
    result = cursor.fetchall()
    print(result)
    
except:
    print("Somthing went wrong")

finally:
    if connection.is_connected():
        connection.close()
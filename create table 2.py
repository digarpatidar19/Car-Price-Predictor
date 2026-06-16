import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="system123",database="k19lc")
my_cursor=mydb.cursor()

my_cursor.execute("Create table carprice(brand varchar(255),carprice int(20),owner varchar(255),distance int(20),year int(20),estimateprice int(20))")

import mysql.connector
mydb=mysql.connector.connect(host="localhost",user="root",passwd="system123",database='k19lc')
my_cursor=mydb.cursor()
my_cursor.execute("create table signup(username varchar(255),password varchar(255))") 

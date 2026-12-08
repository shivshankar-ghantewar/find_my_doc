import sqlite3  as sq        

con=sq.connect("findmydoc.db")
cur=con.cursor()
# cur.execute("create table if not exists Adminlogin(id INTEGER PRIMARY KEY AUTOINCREMENT, email varchar(50),password varchar(10))")
cur.execute("insert into Adminlogin (email,password)  values(?,?)",["arjun@gmail.com",12345])
# cur.execute("select * from Adminlogin where email=? and password=?",[em,ps])
con.commit()
con.close()
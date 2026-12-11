import mysql.connector

class student_info:

    con = mysql.connector.connect(

    host ="localhost",
    user = "root",
    password = "1066",
    database = "sample"
    )
    def insertdata(self):

     cur =  self.con.cursor()
     cur.execute("insert into students(id,name,age)values(%s,%s,%s)",(3,'esik','23'))
     self.con.commit()
     print("inserted !")
     cur.close()
     self.con.close()


    def deletedata(self):
     
        cur =  self.con.cursor()
        cur.execute("delete from students where id = %s",(3,))
        self.con.commit()
        print("deleted !")
        cur.close()
        self.con.close()
   
    def updatedata(self):
         
            cur =  self.con.cursor()
            cur.execute("update students set name = %s where id= %s",("jason", 1))
            self.con.commit()
            print("updated !")
            cur.close()
            self.con.close()

    def getalldata(self):

        cur = self.con.cursor()
        cur.execute("select*from students",{})
        record = cur.fetchall()
        for r in record:
              print(r)

        cur.close
        self.con.close
    

stud =  student_info()
# stud.deletedata()
# stud.insertdata()
# stud.updatedata()
stud.getalldata()

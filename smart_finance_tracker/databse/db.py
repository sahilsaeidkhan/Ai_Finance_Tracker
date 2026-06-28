import sqlite3

class DatabaseManager():

    def __init__(self , db_name = "finance.db"):

     self.connection = sqlite3.connect(db_name)
     self.cursor = self.connection.cursor()

     self.create_table()

    def create_table(self):
       self.cursor.execute(
         """ CREATE TABLE IF NOT EXISTS TRANSACTIONS (
             
            id INTEGER PRIMARY KEY AUTOINCREMENT , 
            amount REAL NOT NULL , 
            category TEXT NOT NULL,
            type TEXT NOT NULL ,
            date TEXT NOT NULL 

          )"""

       )

       self.connection.commit()

    def add_transactions(self,amount,category,type,date):
       self.cursor.execute(
          
          """ INSERT INTO transactions (
          amount , category , type , date)
          VALUES (?,?,?,?)""",
          ( amount , category, type , date)

       )
       self.connection.commit()

    def get_all_transactions(self):
       self.cursor.execute(
          """SELECT * FROM TRANSACTIONS"""
       )
       return self.cursor.fetchall()
    
    def update_transactions(self,id,amount,category,type,date):
       self.cursor.execute(
          """UPDATE TRANSACTIONS
          SET amount = ? , category = ? , type = ? , date = ?
          WHERE id = ?
          """ , ( amount , category , type,date , id)
       ) 
       self.connection.commit()


    def delete_transactions(self, id):
       self.cursor.execute(
          """DELETE FROM transactions WHERE id = ?  """ ,
            ( id , )
       )
       self.connection.commit()

    def close_connection(self):
       self.connection.close()







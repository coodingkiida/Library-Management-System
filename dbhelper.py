import os
import mysql.connector
from dotenv import load_dotenv
from member import Member
from book import Book
from borrow_record import BorrowRecord
class DbHelper:
    def __init__(self):
        load_dotenv()

        self.conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
        

        self.cursor = self.conn.cursor()

        print("Database connected succesfully !!")





#---------------------------------------------------------add book/add member----------------------------------------------------------
    def add_member(self,name,email,phone):
        query="""Insert into members(
        name,
        email,
        phone) values (%s,%s,%s)"""

        values = (name,email,phone)
        self.cursor.execute(query,values)
        self.conn.commit()
        return self.cursor.lastrowid

    def add_book(self,title,author,price,total_copies):
        query = """ insert into books
	    (
        title,
        author,
        price,
        total_copies)
            values(%s,%s,%s,%s)"""

        values = (title,author,price,total_copies)
        self.cursor.execute(query,values)
        self.conn.commit()
        return self.cursor.lastrowid

    def add_borrow_record(self,book_id,member_id,issue_date):
        query = "insert into borrow_records(book_id,member_id,issue_date,status) values (%s,%s,%s,%s)"
        values = (book_id,member_id,issue_date,"Borrowed")
        self.cursor.execute(query,values)
        self.conn.commit()
        return self.cursor.lastrowid









    
#----------------------------------------------------------------------get member/get book-------------------------------------------------
    def get_all_member(self):
        query = """select * from members"""
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        members=[]
        for row in result:
            member = Member(row[0],
                            row[1],
                            row[2],
                            row[3])
            members.append(member)
        return members

    def get_member_by_id(self,member_id):
        query = """select * from members where member_id = %s"""
        values = (member_id,)
        self.cursor.execute(query,values)
        result = self.cursor.fetchone()

        if result:
            member = Member(result[0],result[1],result[2],result[3])
            return member
        return None

    def get_all_books(self):
        query = """ select * from books"""
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        books=[]
        for row in result:
            book = Book(row[0],row[1],row[2],row[3],row[4],row[5])
            books.append(book)
        return books

    def get_all_borrow_records(self):
        query = """select * from borrow_records"""
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        records = []
        for row in result:
            res = BorrowRecord(row[0],row[1],row[2],row[3],row[4],row[5])
            records.append(res)
        return records
    
    def get_book_by_id(self,book_id):
        query = """select * from books where book_id = %s"""
        self.cursor.execute(query,(book_id,))
        result = self.cursor.fetchone()
        if result:
            book = Book(
                result[0],
                result[1],
                result[2],
                result[3],
                result[4],
                result[5]
            )
            return book
        return None

#---------------------------------------------------------------------------------------------------------------------------------

    







 #------------------------------------------delete member/delete book---------------------------------------       
    def delete_member(self,member_id):
        query = """ Delete from members where member_id = %s"""
        value = (member_id,)
        result = self.cursor.execute(query,value)
        self.conn.commit()
        if self.cursor.rowcount>0:
            return f"Member deleted succesfully"
        else:
            return "No member found with this member id"

    def delete_book(self,book_id):
        query = """delete from books where book_id = %s"""
        self.cursor.execute(query,(book_id,))
        self.conn.commit()
        if self.cursor.rowcount > 0:
            return f"Succesfully Deleted the book from the data base with book id :={book_id}"

        else:
            return f"No book found with the book id -{book_id}"
#-------------------------------------------------------------------------------------------------------------------------
    def update_book_price(self,book_id,new_price):
        query = """ update books set price = %s where book_id = %s"""
        self.cursor.execute(query,(new_price,book_id))
        self.conn.commit()
        if self.cursor.rowcount>0:
            return f"Book price is updated succesfully"
        else:
            return f"Book not found !!"

    def update_member(self,member_id,n,name):
        if n=="1":
            query = "update members set name = %s where member_id = %s"
            values = (name,member_id)
            self.cursor.execute(query,values)
            self.conn.commit()
            if self.cursor.rowcount>0:
                return f"Member name is updated succesfully"
            else:
                return f"Member not found !!"
        if n=="2":
            query = "update members set email = %s where member_id = %s"
            values = (name,member_id)
            self.cursor.execute(query,values)
            self.conn.commit()
            if self.cursor.rowcount>0:
                return f"Member email is updated succesfully"
            else:
                return f"Member not found !!"
        if n=="3":
            query = "update members set phone = %s where member_id = %s"
            values = (name,member_id)
            self.cursor.execute(query,values)
            self.conn.commit()
            if self.cursor.rowcount>0:
                return f"phone number is updated succesfully"
            else:
                return f"Member not found !!"
        
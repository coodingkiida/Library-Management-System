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
        total_copies,
        available_copies)
            values(%s,%s,%s,%s,%s)"""

        values = (title,author,price,total_copies,total_copies)
        self.cursor.execute(query,values)
        self.conn.commit()
        return self.cursor.lastrowid

    def add_borrow_record(self,book_id,member_id,issue_date):
        try:
            #step 1:- Lock and check the book
            query = "Select * from books where book_id = %s"
            values = (book_id,)
            self.cursor.execute(query,values)
            result = self.cursor.fetchone()
            if result is None:
                self.conn.rollback()
                return 1 #No book found with this book id
            
            # step 2:- checking if user is a member of library or not 
            query = """select * from members where member_id = %s"""
            self.cursor.execute(query,(member_id,))
            result = self.cursor.fetchone()
            if result is None:
                self.conn.rollback()
                return 2 # Member not found of libarary
            query1 = """update books set available_copies = available_copies -1 where book_id = %s and available_copies >0 """
            values = (book_id,)
            self.cursor.execute(query1,values)
            if self.cursor.rowcount==0:
                self.conn.rollback()
                return None # No book is available for borrowing 

            #step 3 :- checking duplicate records 
            query1 = """
                SELECT record_id
                FROM borrow_records
                WHERE book_id = %s
                AND member_id = %s
                AND status = 'Borrowed'
                LIMIT 1
                     """

            self.cursor.execute(query1, (book_id, member_id))
            existing_record = self.cursor.fetchone()

            if existing_record:
                self.conn.rollback()
                return 3 # book is already borrowed
            query = "insert into borrow_records(book_id,member_id,issue_date,status) values (%s,%s,%s,%s)"
            values = (book_id,member_id,issue_date,"Borrowed")
            self.cursor.execute(query,values)
            self.conn.commit()
            return self.cursor.lastrowid
        except Exception:
            self.conn.rollback()
            return


    def add_book_copies(self, book_id, copies):
        query = """
        UPDATE books
        SET total_copies = total_copies + %s,
            available_copies = available_copies + %s
        WHERE book_id = %s
    """

        self.cursor.execute(query, (copies, copies, book_id))
        self.conn.commit()

        return self.cursor.rowcount



#----------------------------------------------------------------------get member/get book-------------------------------------------------

    def get_book_by_titile(self,title):
        query = """select * from books where title = %s"""
        values = (title,)
        self.cursor.execute(query,values)
        result = self.cursor.fetchone()
        if result:
            return Book(*result)
        return None
        

    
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

    def get_borrowing_history_by_member(self, member_id):
        query = """
            SELECT
                br.record_id,
                b.title,
                m.name,
                br.issue_date,
                br.return_date,
                br.status
            FROM borrow_records br
            INNER JOIN books b
                ON br.book_id = b.book_id
            INNER JOIN members m
                ON br.member_id = m.member_id
            WHERE br.member_id = %s
        """

        self.cursor.execute(query, (member_id,))
        result = self.cursor.fetchall()
        if self.cursor.rowcount==0:
            return 1
        for record in result:
            print(record)




    def get_all_borrow_records(self):
        query = """select * from borrow_records"""
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        records = []
        for row in result:
            res = BorrowRecord(row[0],row[1],row[2],row[3],row[4],row[5])
            records.append(res)
        return records

    def get_issue_date(self,member_id):
        query = """select issue_date from borrow_records where member_id = %s"""
        self.cursor.execute(query,(member_id,))
        result = self.cursor.fetchone()
        return result[0]

    def get_all_borrow_details(self):
        query = """
                    select br.record_id as Record_Id,
                        b.title as Book_Title,
                        m.name as Member_Name,
                        br.issue_date as Issue_Date,
                        br.status as Status
                        from books b join borrow_records br 
                        on
                        b.book_id = br.book_id
                        join members m 
                        on 
                        m.member_id = br.member_id
                           """
        self.cursor.execute(query)
        result = self.cursor.fetchall()
        if self.cursor.rowcount==0:
            return "No record found"
        for record in result:
            print(record)
    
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

    def return_book(self,record_id,return_date):
        # finding the borrow record
        try:
            query="""select * from borrow_records where record_id = %s"""
            values = (record_id,)
            self.cursor.execute(query,values)
            record = self.cursor.fetchone()

            if record is None:
                self.conn.rollback()
                return None # NO record id found for the book 
            book_id=record[1]
            status = record[5]
            
            if status!="Borrowed" :
                self.conn.rollback()
                return 1 #Book is already returned
            query1 = """ update borrow_records set status=%s,return_date=%s where record_id=%s"""
            values = ("Returned",return_date,record_id)
            self.cursor.execute(query1,values)


            query2 = """update books set available_copies=available_copies+1 where book_id = %s"""
            values = (book_id,)
            self.cursor.execute(query2,values)
            self.conn.commit()

            return f"Book returned succesfully"
        except Exception:
            self.conn.rollback()
            raise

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

per1 = DbHelper()
per1.get_issue_date(1)
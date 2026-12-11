from book import Book
from dbhelper import DbHelper
from member import Member
from datetime import date


class Library:
    def __init__(self):
        self.db = DbHelper()

    def add_book(self):
        title = input("enter title of the book:=")
        existing_title = self.db.get_book_by_titile(title)
        if existing_title:
            print("Book is already present")
            return 
        author = input("enter the author name:=")
        price = float(input("enter price of the book:="))
        total_copies = int(input("enter total number of copies:="))
        available_copies = total_copies

        book = Book(None,title,author,price,total_copies,available_copies)

        result = self.db.add_book(book.title,book.author,book.price,book.total_copies)
        if result>0:
            print("Book added succesfully")
            print("Generated book id :-",result)

    def add_member(self):
        member_name = input("enter your name:-")
    
        member_email = input("enter your email:-")
        while True:
            member_phone = input("enter your phone number:-")
            if member_phone.isdigit() and len(member_phone)==10:
                break
            else:
                print("Invalid Phone number")
        member = Member(None, member_name, member_email, member_phone)
        result = self.db.add_member(member.name,member.email,member.phone)
        print("Member added succesfully")
        print("Generated member id :-",result)

    def add_borrow_record(self):
        book_id = int(input("enter the book_id:-"))
        member_id = int(input("enter the member id:-"))
        issue_date = date.today()
        result = self.db.add_borrow_record(book_id,member_id,issue_date)
        print('Borrow record added succesfully')
        print('Generated record id :-',result)

    def borrow_book(self):
        book_id = int(input("enter book id:-"))
        member_id = int(input("enter member id:-"))
        book = self.db.get_book_by_id(book_id)
        if book is None:
            print("Book id not found")
            return 
        member = self.db.get_member_by_id(member_id)
        if member is None:
            print("Member not found")
            return

        if book.available_copies<=0:
            print("Sorry book is not available.")
            return
        
        issue_date = date.today()
        result = self.db.add_borrow_record(book_id,member_id,issue_date)
        if result==1:
            print("Already borrowed sir")
            return
        if result is None:
         print("Unable to borrow book. No copies available.")
        elif result==2:
            print("Member not found !!")
        elif result==3:
            print("Book is already borrowed !!")
        else:
            print("Book borrowed successfully!")
            print("Borrowing Record ID:", result)




    def get_all_borrow_records(self):
        result = self.db.get_all_borrow_records()
        for record in result:
            print(record)
    def get_all_members(self):
        result = self.db.get_all_member()
        if not result:
            print("No book found")
        else:
            for member in result:
                print(member)
    def get_member_by_id(self):
        member_id = int(input("enter member id:-"))
        result = self.db.get_member_by_id(member_id)
        if result is None:
            print("No member found")
            return
        else:
            print(result)

    def get_all_borrow_details(self):
        result = self.db.get_all_borrow_details()
        print(result)

    def get_all_borrow_details_by_member_id(self):
        member_id = int(input("enter member id:-"))
        result = self.db.get_borrowing_history_by_member(member_id)
        if result==1:
            print("No borrow record for the member !!")
        else:
            print(result)

    def calculate_fine(self):
        member_id = int(input("enter member id:-"))
        issue_date = self.db.get_issue_date(member_id)
        return_date = date.today()
        borrowed_days = (return_date-issue_date).days
        fine = 0

        if borrowed_days>14:
            late_days = borrowed_days - 14
            fine = late_days * 5

            print("Borrowed days:", borrowed_days)
            print("Late days:", late_days)
            print("Fine: ₹", fine)
        else:
            print("No Fine ..")
            print("Availabe days to return:-",14-borrowed_days)
            return
        print("Fine :-")

    

    def get_all_books(self):
        books = self.db.get_all_books()
        if not books: # not keyword is used for empty list 
            print("No Book found")
        else:
            for book in books:
                print(book)

    def delete_member(self):
        member_id = int(input("enter the member id :- "))
        result = self.db.delete_member(member_id)
        print(result)

    def return_book(self):
        record_id = int(input("enter borrowing record id:-"))
        return_date = date.today()
        result = self.db.return_book(record_id,return_date)
        if result is None:
            print("No record found for the book !!")
        elif result==1:
            print("Book is already returned !!")
        else:
            print(result)


    def delete_book(self):
        book_id = int(input("enter book id :- "))
        bok = self.db.delete_book(book_id)
        print(bok)

    def update_member(self):
        member_id = input("enter member id:-")
        print('1.Update name\n2.Update email\n3.Update phone number2\n4.Exit')
        
        while True:
            n = input("enter your choice (1-3):-")
            if n in ["1","2","3","4"]:
                break
            else:
                print("enter a valid choice !!")
        if n=="1":
            name = input("enter the new name:-")
        if n=="2":
            name = input("enter the new email:-")
        if n=="3":
            name = input("enter the new phone:-")
            while True:
                name = input("enter the new phone:-")
                if name.isdigit() and len(name)==10:
                    break
                else:
                    print("invalid phone number")
        if n=="4":
            print("Update cancelled succesfully")
            return
        result = self.db.update_member(member_id,n,name)
        print(result)
 
        

        

    def update_book_price(self):
        book_id = int(input("Enter a book id :-"))
        result1 = self.db.get_book_by_id(book_id)
        if result1 is None:
            print("Book id not found")
            return # takes everything from out of the loop 
        
        price = float(input("Enter new price of the book:-"))
        result = self.db.update_book_price(book_id,price)
        print(result)

 

    def menu(self):
        while True:
            print("-------Library Management System------------------")
            print(" 1. Add a book")
            print(" 2. Get all books")
            print(" 3. Delete book")
            print(" 4. Update book price")
            print(" 5. Add a member")
            print(" 6. Get all members")
            print(" 7. Search member by Id")
            print(" 8. Exit")
            result = input("Enter your choice :-")
            if result =="1":
                self.add_book()
            elif result =="2":
                self.get_all_books()
            elif result =="3":
                self.delete_book()
            elif result=="4":
                self.update_book_price()
            elif result=="5":
                self.add_member()
            elif result=="6":
                self.get_all_members()
            elif result=="7":
                self.get_member_by_id()
            elif result=="8":
                print("Thank you for using our library")
                break
            else:
                print("Enter a valid choice")
        
                
per1 = Library()         
# if __name__=="__main__":
#     lib = Library()
#     lib.menu()

per1.calculate_fine()




# per1.update_book_price() return None from db helper
# per1.delete_book() # this return a string from db helper
# per1.get_all_books() # get all books is method from the library not from other class 

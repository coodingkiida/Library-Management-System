class Book:
    def __init__(self,book_id,title,author,price,total_copies,available_copies):
        self.bi = book_id
        self.title = title 
        self.author = author
        self.price = price
        self.total_copies = total_copies
        self.available_copies = available_copies

    def __str__(self):
        return f"Book Id:-{self.bi}\nBook Title :- {self.title}\nAuthor :- {self.author}\nPrice of the book :- {self.price} \nTotal copies:- {self.total_copies}\nAvailable Copies:-{self.available_copies}\n--------------------"

    
    
class BorrowRecord:
    def __init__(self,record_id,book_id,member_id,issue_date,return_date,status):
        self.record_id = record_id
        self.book_id = book_id
        self.member_id = member_id
        self.issue_date = issue_date
        self.return_date = return_date
        self.status = status
    def __str__(self):
        return (f"Record Id :-{self.record_id}\n"
                f"Book Id:-{self.book_id}\n"
                f"Member Id:-{self.member_id}\n"
                f"Issue date:-{self.issue_date}\n"
                f"return_date:-{self.return_date}\n"
                f"Status:-{self.status}\n--------------------------"
        )
record = BorrowRecord(
    1, 10, 5,
    "2026-12-09",
    None,
    "Borrowed"
)
print(record)
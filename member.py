
class Member:
    def __init__(self,member_id,name,email,phone):

        # Validation of phone
        if len(phone)!=10:
            raise ValueError("Invalid phone number len !!")
        if not phone.isdigit():
            raise ValueError("Invalid data type of phone number")
        self.member_id = member_id
        self.name = name 
        self.email = email 
        self.phone = phone 
    def __str__(self):
        return f"Member Id:-{self.member_id}\nMember name:-{self.name}\nEmail:-{self.email}\nPhone:-{self.phone}\n--------------"
        
class Book:
    def __init__(self,title, author):
    self.title = title
    self.author = author
    self. is_borrowed = False

    def borrow(self):
        self . is_borrowed = True

    b1 = book("how to ride a dragon" , "anderdingus")

    b1.borrow(True)
    b1. return_book(False)

print(b1.is_borrowed)
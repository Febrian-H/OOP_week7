class Member:
    def __init__(self,name, member_id):
        self.__name = name
        self.__memberid = member_id
        self.__borrowed_books = []

    def borrow_book(self,book_name):
        if book_name not in self.__borrowed_books:
            self.__borrowed_books.append(book_name)
        else:
            print("Book already borrowed")

    def return_book(self,book_name):
        if book_name in self.__borrowed_books:
            self.__borrowed_books.remove(book_name)
        else:
            print("Book is not there")

    def show_info(self):
        print(f'{self.__name} borrowed {self.__borrowed_books}')

    def set_name(self,name):
        if name == "":
            print("Invalid")
        else:
            self.__name = name

    def get_name(self):
        return self.__name
    
member1 = Member("Alice", "M001")
member1.borrow_book("Harry Potter")
member1.borrow_book("The Hobbit")
member1.show_info()

member1.return_book("Harry Potter")
member1.show_info()
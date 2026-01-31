class Library:
    def __init__(self,name,books=None):
        self.name = name
        self.books = books if books else []
    def list_books(self):
        for book in self.books:
            book.display()
    def filter(self,name='',author='',date=None):
        filter_list = []
        for book in self.books:
            if (not name or name.capitalize() in book.name.capitalize()) and \
                    (not author or author.capitalize() in book.author.capitalize()) and \
                    (date is None or date == book.date):
                filter_list.append(book)
        return filter_list
    def delete_book(self,book):
        if book in self.books:
            self.books.remove(book)
        else:
            print("Такой книги нет")
    def add_book(self,book):
        self.books.append(book)
    @staticmethod
    def as_table(book_list):
        for book in book_list:
            book.display()

class Book:
    def __init__(self,name,author=None,date=None) -> None:
        self.name = name
        self.author = author if author else ''
        self.date = date if date else ''
    def display(self):
        print( f"{self.name:<30} {self.author:20} {self.date:>5}")
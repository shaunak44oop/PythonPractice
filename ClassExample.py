class Book:
    author="Shaunak"
    title="Programming"
    price=500.00 #Initial values are required for class-level variables

    @classmethod #beginning of class-level method
    def display_details(cls):
        print(cls.author,cls.title,cls.price)

    def __init__(self, numberofpages): #init-> initialisation
        self.numberofpages=numberofpages

    def print(self):
        print(self.numberofpages, Book.author) #instance memory accesses static memory

    @staticmethod
    def staticmethod():
        print(Book.author)#same as class method but without "cls" keyword

if __name__=="__main__":
    book1=Book(numberofpages=345)
    Book.author="Shaunak"
    Book.title="Programming"
    Book.price=500.00
    Book.display_details()
    book1.print()
    Book.staticmethod()
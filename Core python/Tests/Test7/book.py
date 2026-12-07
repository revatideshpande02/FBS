class Book:
    def __init__(self,bid,name,price,author):
        self.bid=bid
        self.name = name
        self.price = price
        self.author = author

def getid(self):
    return self.id
def setid(self,newid):
    self.id = newid

def getname(self):
    return self.name
def setname(self,newname):
    self.name = newname

def getprice(self):
    return self.price
def setprice(self,newprice):
    self.price = newprice

def getauthor(self):
    return self.author
def setauthor(self,newauthor):
    self.author = newauthor

books={}

def add_book():
    bid = int(input('Enter bid: '))
    name = input('Enter name: ')
    price = int(input('Enter price: '))
    author = input('Enter author: ')

    books[bid] = {"name" : name ,
                  "price" : price ,
                  "author" : author
                  }
    print("book added successfully")

def delete_book():
    bid = int(input('Enter bid: '))
    if bid in books:
        del books[bid]
        print("book deleted successfully")
    else:
        print("book not found")

def display_books():
    if not books:
        print("No books found")
    else:
        for bid,details in books.items():
            print("book id :",bid)
            print("book name :",details["name"])
            print("book price:",details["price"])
            print("book author:",details["author"])
            print("---------------------")

def search_book():
    bid = int(input('Enter bid: '))
    if bid in books:
        print("Book found")
        print("book id :",bid)
        print("book name :",books[bid]["name"])
        print("book price:",books[bid]["price"])
        print("book author:",books[bid]["author"])
    else:
        print("Book not found")
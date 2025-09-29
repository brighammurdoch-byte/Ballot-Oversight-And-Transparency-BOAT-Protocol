class Book:
    def __init__ (self, name, pages, author):
        self.name = name
        self.pages = pages
        self.author = author

    def say_book(self):
        print(self.name + " by " + self.author)

    def give_pages(self):
        print("Pages: " + str(self.pages))

Bible = Book("Bible", 1000, "God")

Bible.say_book()
Bible.give_pages()

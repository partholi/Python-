class Library:

    def __init__(self):
        self.no_of_books = 4
        self.books = [["adventure", "one peace" , "naruto"],["comedy", "gollmal", "housefull"]]

    def add_book(self, category , book):
        for catg , books in enumerate(self.books):
            if category in self.books:
                self.books.append(book)
                print(f"The book {book} has been added to the category {category} of the library.")
                break

            elif category not in self.books:
                print(f"The category {category} is not in the library.")
                print("Creating new category")
                new_catg = [category, book]
                self.books.append(new_catg)
                print(f"The book {book} has been added to the category {category} of the library.")
                break



    def show_books(self , category):
        for catg , books in enumerate(self.books):
            if category in self.books:
                print(books[1:])
                break
            else :
                print("The category is not in the library.")
                break




book = Library()
book.show_books("adventu" )
book.add_book("comedy","my first love story")
book.show_books("comedy")
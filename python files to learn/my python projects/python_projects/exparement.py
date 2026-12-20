book_number = "978-0-306-40615-7"
book_number = book_number.replace("-", "")
print(type(book_number), book_number)
if len(book_number) != 13:
    pass

if not book_number.startswith("978") or book_number.startswith("979"):
    pass

for char in book_number:
    print(type(char))
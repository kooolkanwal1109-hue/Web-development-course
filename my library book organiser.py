books = ["Matilda", "The Jungle Book", "Charlotte's Web", "Holes"]

print("Books:", len(books), books)
print("First:", books[0], "| Last:", books[-1])               

shelves = ["C1", "H2", "M1", "W3"]

shelf_of = dict(zip(books, shelves))
print("Shelf map:", shelf_of)


def where_is(book):
    """Return the shelf code, or a message if the library does not have the book."""


for title in ["Holes", "Dune"]:                                
    print(title, "->", where_is(title))

librarian = {"name": "Ms. Paula", "desk": "Front"}             
# Author: Hilmar Chester
# Date: November 29, 2026
# Description: Organizes and displays a library book collection.
# Tier: Base Level
#
# BASE Test Results:
# Paste the output from your run here.


class Book:
    # Store the details and borrowing status for one book.
    def __init__(self, title, author, isbn, year, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.year = year
        self.genre = genre
        self.available = True
        self.borrower = None

    # Return the book details in a clear, aligned format.
    def __str__(self):
        return (
            f"{self.isbn:<15} | {self.title:<28} | {self.author:<22}\n"
            f"{self.year:<4} | {self.genre:<20} | {self.get_status()}"
        )

    # Check out the book if it is available and record the patron's name.
    def check_out(self, patron_name):
        if self.available:
            self.available = False
            self.borrower = patron_name
            return True
        return False

    # Make the book available again and clear its borrower.
    def return_book(self):
        self.available = True
        self.borrower = None
        return f"'{self.title}' has been returned and is now available."

    # Describe whether the book is available or who has borrowed it.
    def get_status(self):
        if self.available:
            return "Available"
        return f"Checked out to {self.borrower}"


if __name__ == "__main__":
    # Create six starter books for the collection.
    collection = [
        Book("The Hunger Games", "Suzanne Collins",
             "9780439023481", 2008, "Dystopian Fiction"),
        Book("The Martian", "Andy Weir",
             "9780553418026", 2014, "Science Fiction"),
        Book("The Book Thief", "Markus Zusak",
             "9780375831003", 2006, "Historical Fiction"),
        Book("1984", "George Orwell",
             "9780451524935", 1949, "Dystopian Fiction"),
        Book("To Kill a Mockingbird", "Harper Lee",
             "9780061120084", 1960, "Classic Fiction"),
        Book("A Game of Thrones", "George R. R. Martin",
             "9780553103540", 1996, "Fantasy"),
    ]

    # Display all books using each book's __str__ method.
    print("=" * 78)
    print("                          FULL BOOK COLLECTION")
    print("=" * 78)
    print(f"{'ISBN':<15} | {'TITLE':<28} | {'AUTHOR':<22}")
    print(f"{'YEAR':<4} | {'GENRE':<20} | STATUS")
    print("-" * 78)

    for book in collection:
        print(book)
        print("-" * 78)

    # Check out the first two books to different patrons.
    print("\nCHECKOUT RESULTS")

    first_patron = "Ashley"
    second_patron = "Simon"

    if collection[0].check_out(first_patron):
        print(f"'{collection[0].title}' checked out to {first_patron}.")
    else:
        print(f"'{collection[0].title}' is already checked out.")

    if collection[1].check_out(second_patron):
        print(f"'{collection[1].title}' checked out to {second_patron}.")
    else:
        print(f"'{collection[1].title}' is already checked out.")

    # Try checking out the first book again.
    if collection[0].check_out("Devon"):
        print(f"'{collection[0].title}' checked out successfully.")
    else:
        print(f"'{collection[0].title}' is already checked out.")

    # Return the second book and show the confirmation.
    print("\nRETURN RESULT")
    print(collection[1].return_book())

    # Run the checks on A Game of Thrones, which is in the collection.
    test_book = collection[5]

    print("\nCHECKS ON A GAME OF THRONES")
    print("-" * 78)

    # Print the book's details and its initial Available status.
    print("\nBook details:")
    print(test_book)

    # Check out the available book and show its state.
    checkout_result = test_book.check_out("Malik")
    print("\nCheckout on available book:")
    print("Result:", checkout_result)
    print("Available:", test_book.available)
    print("Borrower:", test_book.borrower)

    # Try checking it out again and confirm its state remains unchanged.
    available_before = test_book.available
    borrower_before = test_book.borrower
    repeat_checkout_result = test_book.check_out("Renee")

    print("\nCheckout on already checked-out book:")
    print("Result:", repeat_checkout_result)
    print(
        "State unchanged:",
        test_book.available == available_before
        and test_book.borrower == borrower_before
    )

    # Return the book and show its updated state.
    print("\nReturn checked-out book:")
    print(test_book.return_book())
    print("Available:", test_book.available)
    print("Borrower:", test_book.borrower)

    # Display books alphabetically without changing the collection's order.
    original_titles = [book.title for book in collection]
    sorted_collection = sorted(collection, key=lambda book: book.title)

    print("\nBOOKS SORTED BY TITLE")
    print("-" * 78)

    for book in sorted_collection:
        print(book)
        print("-" * 78)

    print(
        "Original collection order preserved:",
        original_titles == [book.title for book in collection]
    )

    # Use a list comprehension to select only available books.
    available_books = [
        book for book in collection if book.available is True
    ]

    print("\nAVAILABLE BOOKS")
    print("-" * 78)

    for book in available_books:
        print(book)
        print("-" * 78)
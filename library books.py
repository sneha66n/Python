from collections import defaultdict, Counter

def get_library_data():
    n = int(input("Enter the number of library members: "))
    members_data = {}

    for _ in range(n):
        name = input("Enter member name: ")
        borrowed_books = input("Enter borrowed books (comma-separated, leave empty if none): ")
        books = borrowed_books.split(",") if borrowed_books else []
        books = [book.strip() for book in books if book.strip()]
        members_data[name] = books

    return members_data

def compute_average_borrowed(members_data):
    total_books = sum(len(books) for books in members_data.values())
    average = total_books / len(members_data) if members_data else 0
    return average

def find_highest_lowest_borrowed_books(members_data):
    book_count = defaultdict(int)
    for books in members_data.values():
        for book in books:
            book_count[book] += 1

    if not book_count:
        return None, None

    max_book = max(book_count.items(), key=lambda x: x[1])
    min_book = min(book_count.items(), key=lambda x: x[1])
    return max_book, min_book

def count_non_borrowers(members_data):
    return sum(1 for books in members_data.values() if len(books) == 0)

def find_most_frequent_book(members_data):
    all_books = []
    for books in members_data.values():
        all_books.extend(books)

    if not all_books:
        return None

    book_freq = Counter(all_books)
    mode_books = book_freq.most_common(1)
    return mode_books[0]

if __name__ == "__main__":
    print("Welcome to the Library Management System")
    members_data = get_library_data()

    avg = compute_average_borrowed(members_data)
    print(f"\n Average number of books borrowed: {avg:.2f}")

    max_book, min_book = find_highest_lowest_borrowed_books(members_data)
    if max_book:
        print(f" Most borrowed book: {max_book[0]} ({max_book[1]} times)")
        print(f" Least borrowed book: {min_book[0]} ({min_book[1]} times)")
    else:
        print(" No book borrowings found.")

    non_borrowers = count_non_borrowers(members_data)
    print(f" Number of members who didn't borrow any books: {non_borrowers}")

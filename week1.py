# Problem 1
word = input("Enter a word: ")
vowels = "aeiouAEIOU"
count = 0
for char in word:
    if char in vowels:
        count += 1
print(f"Number of vowels in '{word}': {count}")

# problem 2
animals = ['tiger', 'elephant', 'monkey', 'zebra', 'panther']
print("Animals in all caps:")
for animal in animals:
    print(animal.upper())

# Problem 3
for i in range(1, 21):
    if i % 2 == 0:
        print(f"{i} is even")
    else:
        print(f"{i} is odd")

# Problem 4
text = input("Enter a string to check if it's a palindrome: ")
if text.lower() == text[::-1].lower():
    print(f"'{text}' is a palindrome.")
else:
    print(f"'{text}' is not a palindrome.")

# Problem 5
def sum_of_integers(a, b):
    return a + b

a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))
print("Sum:", sum_of_integers(a, b))

books = [
    {
        "title": "The Great Gatsby",
        "author": "F. Scott Fitzgerald",
        "genre": "Fiction",
        "rating": 4.2
    },
    {
        "title": "To Kill a Mockingbird",
        "author": "Harper Lee",
        "genre": "Classic",
        "rating": 4.5
    },
    {
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian",
        "rating": 4.8
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "genre": "Romance",
        "rating": 4.7
    },
    {
        "title": "Harry Potter and the Sorcerer's Stone",
        "author": "J.K. Rowling",
        "genre": "Fantasy",
        "rating": 4.9
    },
    {
        "title": "The Catcher in the Rye",
        "author": "J.D. Salinger",
        "genre": "Coming-of-age",
        "rating": 4.1
    }
]


# Challenge 1
def check_rating(book):
    rating = book.get("rating", 0)
    if rating <= 4.0:
        return "low"
    elif rating <= 4.5:
        return "medium"
    else:
        return "high"


# Challenge 2
def average_rating_by_genre(books, genre):
    genre_books = [b for b in books if b["genre"].lower() == genre.lower()]
    if not genre_books:
        return f"No books found in the genre: '{genre}'."
    avg = sum(b["rating"] for b in genre_books) / len(genre_books)
    return f"Average rating for the genre: '{genre}' is {avg:.2f}"


# Challenge 3
def books_by_author(books, author):
    author_books = [b["title"] for b in books if b["author"].lower() == author.lower()]
    if not author_books:
        return f"No books found by author '{author}'."
    return author_books

print("Ratings:")
for b in books:
    print(f"{b['title']} → {check_rating(b)}")

print("\nAverage Ratings:")
print(average_rating_by_genre(books, "Fiction"))
print(average_rating_by_genre(books, "Fantasy"))
print(average_rating_by_genre(books, "Science"))

print("\nBooks by Author:")
print(books_by_author(books, "George Orwell"))
print(books_by_author(books, "J.K. Rowling"))
print(books_by_author(books, "Unknown Author"))
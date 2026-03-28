# Library Management System - Books.

from models.library import Library
from models.block import Block
from models.book import Book
from models.author import Author
from custom_exceptions import (
    BlockDoesNotExist, NoAppropriateGenre, BookDoesNotExist,
    AuthorDoesNotExist, NotSupportedGenre
)

library = Library()


def add_block():
    genre = input("  genre: ").strip().lower()
    try:
        block = Block(genre=genre)
        library.add_block(block)
        print(f"  block '{genre}' created.")
    except NotSupportedGenre as e:
        print(f"  error: {e}")


def add_book():
    genre = input("  genre: ").strip().lower()
    title = input("  title: ").strip()
    author_name = input("  author: ").strip()
    edition = input("  edition: ").strip()
    try:
        author = Author(name=author_name)
        book = Book(name=title, genre=genre, author=author, edition=edition)
        library.add_book(book)
        print(f"  book added. isbn: {book.isbn}")
    except (NoAppropriateGenre, BlockDoesNotExist, TypeError, ValueError) as e:
        print(f"  error: {e}")


def search_by_title():
    title = input("  title: ").strip()
    try:
        books = library.search_by_title(title)
        print(f"  found {len(books)} copy(s):")
        for b in books:
            print(f"    - {b.author.name} | {b.genre} | {b.edition} | isbn: {b.isbn}")
    except BookDoesNotExist as e:
        print(f"  {e}")


def search_by_author():
    author = input("  author: ").strip()
    title = input("  title: ").strip()
    try:
        books = library.search_by_author(author, title)
        print(f"  found {len(books)} copy(s) of '{title}' by '{author}':")
        for b in books:
            print(f"    - {b.edition} | isbn: {b.isbn}")
    except (AuthorDoesNotExist, BookDoesNotExist) as e:
        print(f"  {e}")


def main():
    print("Library system. commands: add block, add book, search title, search author, exit")
    while True:
        try:
            cmd = input("\nlibrary $ ").strip().lower()
            if cmd == "add block":
                add_block()
            elif cmd == "add book":
                add_book()
            elif cmd == "search title":
                search_by_title()
            elif cmd == "search author":
                search_by_author()
            elif cmd == "exit":
                print("goodbye.")
                break
            else:
                print("  unknown command. try: add block, add book, search title, search author, exit")
        except (KeyboardInterrupt, EOFError):
            print("\ngoodbye.")
            break


if __name__ == "__main__":
    main()

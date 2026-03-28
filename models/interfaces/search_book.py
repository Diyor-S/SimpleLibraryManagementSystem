from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from models.author import Author
    from models.book import Book


class BookSearch:
    def search_by_title(self, book_name: str) -> "Book":
        pass

    def search_by_author(self, author: "Author", book_name: str) -> "Book":
        pass

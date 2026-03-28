from collections.abc import MutableSet
from typing import TYPE_CHECKING, Iterator

from .author import Author
from models.mixins import ValidateNameMixin, ValidateEditionMixin

from custom_exceptions import InvalidGenreFormat

if TYPE_CHECKING:
    from .block import Block


class Book(ValidateNameMixin, ValidateEditionMixin):
    def __init__(self, name: str, genre: str, author: Author, edition: str) -> None:
        self._validate_name(name)
        self._validate_edition(edition)

        if not isinstance(author, Author):
            raise TypeError("Author should be an instance of 'Author' base class")
        if not isinstance(genre, str) or len(genre) < 3:
            raise InvalidGenreFormat("Correct the genre! str and at least 3 characters long")

        self.name = name
        self.genre = genre
        self.author = author
        self.edition = edition
        self._is_borrowed = False
        self.isbn = self.generate_isbn()

        self.block = None

    def generate_isbn(self) -> int:
        name_part = self.name[0:3]  
        author_part = self.author.name[0:3]
        return hash(self.edition + name_part + author_part)

    @property
    def is_borrowed(self) -> bool:
        return self._is_borrowed
    

class BookSet(MutableSet[Book]):
    def __init__(self, block: "Block") -> None:
        self.block = block
        self.elements = {}

    def add(self, book: Book) -> None:
        # TODO: Fix the add logic
        if not isinstance(book, Book):
            raise TypeError("Can only add the books of type 'Book'")
        if book not in self.elements:
            self.elements[book] = book

    def discard(self, book: Book) -> None:
        pass

    def __iter__(self) -> Iterator[Book]:
        pass

    def __contains__(self, element) -> bool:
        pass

    def __len__(self) -> int:
        pass

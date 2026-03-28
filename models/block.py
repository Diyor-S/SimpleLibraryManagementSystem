from collections.abc import MutableSet
from typing import TYPE_CHECKING, Iterator

from custom_exceptions import NotSupportedGenre
from custom_types import Genre, SUPPORTED_GENRES

from .book import Book, BookSet

if TYPE_CHECKING:
    from models.library import Library


class Block:
    def __init__(self, genre: Genre) -> None:
        self._books: BookSet = BookSet(self)
        self.genre: Genre = genre

        self._library = None

    def remove(self) -> None:
        # TODO: Fix implementation. This is wrong approach.
        self.library.blocks.discard(self)
        self._library = None

    @property
    def genre(self) -> Genre:
        return self._genre

    @genre.setter
    def genre(self, name: Genre) -> None:
        if name not in SUPPORTED_GENRES:
            raise NotSupportedGenre(f"Genre '{name}' is not supported.")

        self._genre = name

    @property
    def library(self) -> "Library":
        return self._library

    @library.setter
    def library(self, library: "Library") -> None:
        if self._library:
            raise ValueError("The Library already exists!")

        self._library = library

    def add_book(self, new_book: Book) -> None:
        self._books.add(new_book)

    def discard_book(self, book: Book) -> None:
        self._books.discard(book)


class BlockSet(MutableSet[Block]):
    def __init__(self, library: "Library") -> None:
        self.library = library
        self.elements: set[Block] = set()

    def add(self, block: Block) -> None:
        if not isinstance(block, Block):
            raise TypeError("Can only add of type 'Block'")
        if block not in self.elements:
            self.elements.add(block)
            block.library = self.library

    def discard(self, block: Block) -> None:
        if not isinstance(block, Block):
            raise TypeError("Should be of type 'Block' to discard")
        if block not in self.elements:
            raise ValueError("Block does is not part of the Block")

        self.elements.remove(block)

    def __iter__(self) -> Iterator[Block]:
        return iter(self.elements)

    def __contains__(self, element: object) -> bool:
        return element in self.elements

    def __len__(self) -> int:
        return len(self.elements)

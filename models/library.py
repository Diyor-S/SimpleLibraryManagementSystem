from models.interfaces.search_book import BookSearch
from models.block import Block, BlockSet
from models.book import Book

from custom_types import Genre
from custom_exceptions import BlockDoesNotExist, NoAppropriateGenre, BookDoesNotExist, AuthorDoesNotExist


class Library(BookSearch):
    library: "Library | None" = None

    def __init__(self) -> None:
        self._blocks: BlockSet = BlockSet(self)
        self.genres: dict[Genre, Block] = {}
        self.titles: dict[str, list[Book]] = {}
        self.authors: dict[str, dict[str, list[Book]]] = {}

    @property
    def blocks(self) -> BlockSet:
        return self._blocks

    def add_block(self, new_block: Block) -> None:
        self._blocks.add(new_block)
        self.genres[new_block.genre] = new_block

    def discard_block(self, block: Block) -> None:
        self._blocks.discard(block)

    def add_book(self, book: Book) -> None:
        if not self._blocks:
            raise BlockDoesNotExist("Block to add Book into does not exist.")

        if not isinstance(book, Book):
            raise TypeError("book must be of type 'Book'")

        if book.genre not in self.genres:
            raise NoAppropriateGenre(f"No support for genre: {book.genre}")

        # O(1) getting the block by genre
        self.genres[book.genre].add_book(book)
        self._add_book_to_titles(book)
        self._add_book_to_authors(book)

        # O(n) iterating over each block to find matching genre.

        # for block in self._blocks:
        #     if block.genre == book.genre:
        #         block.add_book(book)
        #         return

    def remove_book(self, book: Book) -> None:
        self.genres[book.genre].discard_book(book)

    # BookSearch Interface Methods
    def search_by_title(self, book_name: str) -> list[Book]:
        try:
            books = self.titles[book_name]
            return books
        except KeyError:
            raise BookDoesNotExist("There is no such book in the library!")

    def search_by_author(self, author_name: str, book_name: str) -> list[Book]:
        if author_name not in self.authors:
            raise AuthorDoesNotExist("No such author is present in the library!")
        if book_name not in self.authors[author_name]:
            raise BookDoesNotExist(f"No such book for the given author: {author_name}")
        return self.authors[author_name][book_name]

    def _add_book_to_titles(self, book: Book):
        if book.name not in self.titles:
            self.titles[book.name] = []
        self.titles[book.name].append(book)

    def _add_book_to_authors(self, book: Book):
        if book.author.name not in self.authors:
            self.authors[book.author.name] = {}
        if book.name not in self.authors[book.author.name]:
            self.authors[book.author.name][book.name] = []
        self.authors[book.author.name][book.name].append(book)

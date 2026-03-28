from typing import Literal, get_args

Genre = Literal[
    "non-fiction",
    "science",
    "history",
    "biography",
    "fiction",
    "autobiography",
    "fantasy",
    "science_fiction",
    "mystery",
    "thriller",
    "horror",
    "romance",
    "adventure",
    "philosophy",
    "psychology",
    "self_help",
    "politics",
    "economics",
    "technology",
    "art",
    "poetry",
    "drama",
    "children",
    "young_adult",
    "travel",
    "religion",
    "mythology",
]

SUPPORTED_GENRES: frozenset[str] = frozenset(get_args(Genre))

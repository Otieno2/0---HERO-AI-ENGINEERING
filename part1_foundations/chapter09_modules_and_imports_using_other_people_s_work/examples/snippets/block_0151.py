"""A tiny toolkit used by the book's examples."""

from .nums import mean, median
from .text import slugify, word_count

__version__ = "1.0"
__all__ = ["mean", "median", "slugify", "word_count"]

"""Run with: python -m toolkit"""

from . import mean, median, slugify, word_count, __version__


def main():
    title = "My First Blog Post Here"
    print(f"toolkit {__version__}")
    print("slug :", slugify(title))
    print("words:", word_count(title))
    print("mean :", mean([1, 2, 3, 4, 5]))
    print("median:", median([1, 2, 3, 4, 5]))
    print("median (even):", median([4, 1, 3, 2]))


if __name__ == "__main__":
    main()

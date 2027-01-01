## main.py   The program's entry point and file-reading logic

from stats import (
    chars_dict_to_sorted_list,
    get_chars_dict,
    get_num_words,
)


def get_book_text(path):
    with open(path) as f:
        return f.read()


def print_report(book_path, num_words, chars_sorted_list):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for ch, count in chars_sorted_list:
        if not ch.isalpha():
            continue
        print(f"{ch}: {count}")
    print("============= END ===============")


def main():
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    chars_dict = get_chars_dict(text)
    chars_sorted_list = chars_dict_to_sorted_list(chars_dict)
    print_report(book_path, num_words, chars_sorted_list)


if __name__ == "__main__":
    main()


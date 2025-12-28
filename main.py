import sys
from stats import get_num_words,get_file, char_count, sorted_char_count

def main():
    if len(sys.argv) == 2:
        book = sys.argv[1]
    else:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    wc = get_num_words(book)
    cc = get_file(book)
    # print(char_count(cc))
    chars = char_count(cc)
    sorted_chars = sorted_char_count(chars)
    print("============ BOOKBOT ============")
    print("Analyzing book found at books/frankenstein.txt...")
    print("----------- Word Count ----------")
    print(f"Found {wc} total words")
    print("--------- Character Count -------")
    for i in sorted_chars:
        if i['char'].isalpha():
            print(f"{i['char']}: {i['num']}")
    print("============= END ===============")
main()

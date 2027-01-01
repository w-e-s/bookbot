## stats.py   Functions that analyze the text

def get_num_words(text):
    words = text.split()
    return len(words)


def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars


def sort_on(item: tuple[str, int]) -> int:
    return item[1]


def chars_dict_to_sorted_list(num_chars_dict: dict[str, int]) -> list[tuple[str, int]]:
    sorted_list = []
    for ch in num_chars_dict:
        sorted_list.append((ch, num_chars_dict[ch]))
    return sorted(sorted_list, reverse=True, key=sort_on)
    

def clean_text(text):
    return text.strip().lower()


def reverse_text(text):
    return text[::-1]


def count_words(text):
    return len(text.split())


def capitalize_text(text):
    return text.title()


def remove_spaces(text):
    return text.replace(" ", "")

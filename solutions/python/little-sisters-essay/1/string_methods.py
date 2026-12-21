"""Little Sister's Essay - cleanup essay text using string methods."""


def capitalize_title(title):
    """Return the title with the first letter of each word capitalized."""
    return title.title()


def check_sentence_ending(sentence):
    """Return True if the sentence ends with a period."""
    return sentence.endswith(".")


def clean_up_spacing(sentence):
    """Remove leading and trailing whitespace and return the new string."""
    return sentence.strip()


def replace_word_choice(sentence, old_word, new_word):
    """Replace every occurrence of old_word with new_word and return it."""
    return sentence.replace(old_word, new_word)
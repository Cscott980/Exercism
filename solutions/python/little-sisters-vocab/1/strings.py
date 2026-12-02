"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word: str) -> str:
    prefix: str = 'un'
    return prefix + word


def make_word_groups(vocab_words: str) -> str:
    prefix: str = vocab_words[0]
    return f' :: {prefix}'.join(vocab_words)



def remove_suffix_ness(word:str):
    suffix: str = 'ness'
    new_word: str = word[:-len(suffix)]
    if new_word.endswith('i'):
        return new_word[:-1] + 'y'
    return new_word


def adjective_to_verb(sentence:str, index: int):
    suffix: str = 'en'
    new_list: list[str] = sentence.split()
    to_verb: str = new_list[index].rstrip('.')
    if to_verb.endswith('y'):
       to_verb = to_verb[:-1] + 'i'
    return to_verb + suffix
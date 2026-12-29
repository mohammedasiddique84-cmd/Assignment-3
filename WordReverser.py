import re

class WordReverser:
    def reverse_words(self, s: str) -> str:
        words = re.split(r"\s+|(?<=[^\s.])(?=\.\w)", s.strip())
        return " ".join(reversed(words))

reverser = WordReverser()

print(reverser.reverse_words("hello.py"))
print(reverser.reverse_words("the sky is blue"))
print(reverser.reverse_words("  hello    world  "))
print(repr(reverser.reverse_words("   ")))
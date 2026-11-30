class ValidWordAbbr:

    def __init__(self, dictionary: list[str]):
        self.words = {}

        for word in dictionary:
            key = self.abbreviate(word)
            self.words.setdefault(key, set()).add(word)

    def isUnique(self, word: str) -> bool:
        return self.words.get(self.abbreviate(word), {word}) == {word}
    
    def abbreviate(self, word: str) -> str:
        return word if len(word) <= 2 else word[0] + str(len(word) - 2) + word[-1]


# Your ValidWordAbbr object will be instantiated and called as such:
# obj = ValidWordAbbr(dictionary)
# param_1 = obj.isUnique(word)

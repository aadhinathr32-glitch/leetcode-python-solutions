class MagicDictionary:

    def __init__(self):
        self.dictionary = []

    def buildDict(self, dictionary):
        self.dictionary = dictionary

    def search(self, searchWord):
        for word in self.dictionary:
            if len(word) != len(searchWord):
                continue

            differences = 0

            for i in range(len(word)):
                if word[i] != searchWord[i]:
                    differences += 1

                if differences > 1:
                    break

            if differences == 1:
                return True

        return False


if __name__ == "__main__":
    magic_dictionary = MagicDictionary()
    magic_dictionary.buildDict(["hello", "leetcode"])

    assert magic_dictionary.search("hello") is False
    assert magic_dictionary.search("hhllo") is True
    assert magic_dictionary.search("hell") is False
    assert magic_dictionary.search("leetcoded") is False

    print("All sample tests passed.")

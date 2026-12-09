class PrefixTree:

    def __init__(self):
        self.prefix = {}

    def insert(self, word: str) -> None:
        curr = self.prefix
        for i, char in enumerate(word):
            if char not in curr:
                curr[char] = [0, {}]
            if i + 1 == len(word):
                curr[char][0] = 1
            curr = curr[char][1]

    def search(self, word: str) -> bool:
        curr = self.prefix
        last_node = None
        for i, char in enumerate(word):
            if char not in curr:
                return False
            last_node = curr[char]
            curr = curr[char][1]
        
        return last_node[0] == 1

    def startsWith(self, prefix: str) -> bool:
        curr = self.prefix
        for i, char in enumerate(prefix):
            if char not in curr:
                return False
            curr = curr[char][1]
        
        return True
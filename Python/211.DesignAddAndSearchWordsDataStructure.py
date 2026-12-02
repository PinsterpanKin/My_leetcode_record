class WordDictionary:
    def __init__(self):
        self.trie = {}

    def addWord(self, word: str) -> None:
        node = self.trie
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]
        node["#"] = True

    def search(self, word: str) -> bool:
        def dfs(index: int, node: dict) -> bool:
            if index == len(word):
                return "#" in node

            char = word[index]
            if char == ".":
                for key, child in node.items():
                    if key != "#" and dfs(index + 1, child):
                        return True
                return False
            
            if char in node:
                return dfs(index + 1, node[char])
            return False

        return dfs(0, self.trie)
class TreeNode:
    def __init__(self):
        self.children = {}
        self.isWord = False


class WordDictionary:
    def __init__(self):
        self.root = TreeNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TreeNode()
            curr = curr.children[c]
        curr.isWord = True

    def search(self, word: str) -> bool:

        def dfs(curr, i):
            if i == len(word):
                return curr.isWord
            ch = word[i]
            # if ch is not a . or a char that in children -> False
            if ch not in curr.children and ch != ".":
                return False
            # if ch is '0' -> then make a function call with each char
            # if none of the path includes the next char -> return false
            # return True on the first encounter of the entir given word
            if ch == ".":
                for c in curr.children:
                    if dfs(curr.children[c], i + 1):
                        return True
                return False
            # if the ch is a regular char
            return dfs(curr.children[ch], i + 1)

        return dfs(self.root, 0)

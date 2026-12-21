class TreeNode:
    def __init__(self):
        self.children = {}
        self.isWord = False


class WordDictionary:
    def __init__(self):
        self.root = TreeNode()

    # TIME: O(n)
    # SPACE: O(1) auxiliary, O(n) worst case because we may create a node for each char
    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.children:
                curr.children[c] = TreeNode()
            curr = curr.children[c]
        curr.isWord = True

    # TIME: O(n) without wildcards and O(n * 26^k) with k wildcards
    # SPACE: O(n) because of the recursion stack
    def search(self, word: str) -> bool:

        def dfs(curr, i):
            # if we consumed the entire word, check if it's a valid word
            if i == len(word):
                return curr.isWord

            ch = word[i]

            # if ch is neither a '.' nor a char in children -> False
            if ch not in curr.children and ch != ".":
                return False

            # if ch is '.' -> make a recursive call for each child
            # if none of the paths match the remaining word -> return False
            # return True on the first match of the entire given word
            if ch == ".":
                for c in curr.children:
                    if dfs(curr.children[c], i + 1):
                        return True
                return False

            # if ch is a regular char, continue down its path
            return dfs(curr.children[ch], i + 1)

        return dfs(self.root, 0)
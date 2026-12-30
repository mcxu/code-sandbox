# https://leetcode.com/problems/word-ladder/description/

#from collections import deque
import string

class Solution:
    """
    Let n ~ len(wordList)
    Time complexity: O(n * 26 * maxlen(word in wordList)^2)
        queue: max O(n)
        for i in range(len(word)): maxlen(word in wordList)
        for char in ascii_lower: 26
        candidate variable formation: maxlen(word in wordList)
    Space complexity: O(n) 
        wordSet: O(n)
        queue: O(n) assuming word lengths are small
    """
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        wordSet = set(wordList)

        if endWord not in wordSet:
            return 0

        queue = [(beginWord, 1)]

        while queue:
            word, place = queue.pop(0)
            print(f"word: {word}, place: {place}")
            print(f"queue after pop: ", queue)

            if word == endWord: 
                return place

            for i in range(len(word)):
                print("for i: ", i)
                for char in string.ascii_lowercase:
                    candidate = word[:i] + char + word[i+1:]
                    if candidate in wordSet:
                        wordSet.remove(candidate)
                        print("\tremoved from wordSet: ", candidate)
                        print("\twordSet now: ", wordSet)
                        queue.append((candidate, place+1))
                        print("queue after append: ", queue)
        return 0

    def test1(self):
        beginWord = "hit"
        endWord = "cog"
        wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
        result = self.ladderLength(beginWord, endWord, wordList)
        print("result: ", result)

if __name__ == "__main__":
    s = Solution()
    s.test1()
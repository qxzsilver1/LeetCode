class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        codes = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]
        seen = set()

        for word in words:
            code = "".join(codes[ord(c) - ord('a')] for c in word)
            seen.add(code)

        return len(seen)

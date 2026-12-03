class Solution:
    def uniqueMorseRepresentations(self, words: list[str]) -> int:
        morse_code = [".-","-...","-.-.","-..",".","..-.","--.","....","..",".---","-.-",".-..","--","-.","---",".--.","--.-",".-.","...","-","..-","...-",".--","-..-","-.--","--.."]

        seen = {''.join(morse_code[ord(c) - ord('a')] for c in word) for word in words}

        return len(seen)

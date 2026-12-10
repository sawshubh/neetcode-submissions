class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_clean = s.replace("?", "").replace(" ", "").replace(",", "").lower()
        s_rev = []
        for idx in range(len(s) - 1, -1, -1):
            letter = s[idx]
            if letter.isalpha():
                s_rev.append(letter.lower())
        s_rev = "".join(s_rev)
        return s_rev == s_clean
        
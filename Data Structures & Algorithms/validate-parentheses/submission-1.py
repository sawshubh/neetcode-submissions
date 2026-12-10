class Solution:
    def isValid(self, s: str) -> bool:
        b_map = {}
        for b in s:
            if b == "[":
                b_map[b] = "]"
            elif b == "{":
                b_map[b] = "}"
            elif b == "(":
                b_map[b] = ")"

        l = 0
        r = len(s) - 1
        valid = True
        while l < r:
            if s[l] in b_map and b_map[s[l]] != s[r]:
                valid = False
            l += 1
            r -= 1
        
        return valid
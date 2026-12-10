class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if s == t:
            return s
        
        if len(s) < len(t):
            return ""

        s_list = list(s)
        min_str = ""
        min_len = len(s)
        for i in range(len(s)):
            for j in range(i, len(s)):
                if all(c in s[i: j] for c in t):
                    print("true: ", s[i: j], "len: ", len(s[i:j]))
                    cur_min_len = len(s[i:j])
                    if cur_min_len != min_len:
                        min_len = min(min_len, cur_min_len)
                        min_str = s[i:j]

        
        print("min_len: ", min_len)
        print("min_str: ", min_str)
        return min_str

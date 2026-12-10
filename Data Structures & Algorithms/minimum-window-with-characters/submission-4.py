class Solution:
    def minWindow(self, s: str, t: str) -> str:
        target = Counter(t)
        print(target)

        min_len = float('inf')
        result = ""

        for i in range(len(s)):
            for j in range(i, len(s)):

                window = s[i:j+1]
                window_count = Counter(window)
                # print("window_count: ", window_count)

                valid = True

                for ch in target:
                    if window_count[ch] < target[ch]:
                        valid = False
                        break

                if valid:
                    if len(window) < min_len:
                        min_len = len(window)
                        result = window

        return result

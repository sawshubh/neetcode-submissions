class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = {}
        for word in strs:
            st_word = sorted(word)
            print(st_word)
            print(type(st_word))
            if st_word in hash_map:
                hash_map[st_word].append(word)
            hash_map[st_word] = []
            hash_map[st_word].append(word)
        
        print(hash_map)


        
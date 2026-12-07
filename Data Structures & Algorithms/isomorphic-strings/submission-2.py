class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        map_s_a_t = {}
        map_t_a_s = {}

        for char_s, char_t in zip(s, t):
 
            if char_s in map_s_a_t and map_s_a_t[char_s] != char_t:
                return False
  
            if char_t in map_t_a_s and map_t_a_s[char_t] != char_s:
                return False

            map_s_a_t[char_s] = char_t
            map_t_a_s[char_t] = char_s

        return True
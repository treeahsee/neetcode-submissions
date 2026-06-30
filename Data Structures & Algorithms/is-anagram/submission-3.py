class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        s_dict , t_dict = {}, {}
        def inc(d: dict, amt: int, string: str) -> None:
            if amt > 0:
                d[string[i]] += amt
            else:
                d[string[i]] = 1

        for i in range(len(s)):
            inc(s_dict, s_dict.get(s[i], 0), s)
            inc(t_dict, t_dict.get(t[i], 0), t)

        return True if s_dict == t_dict else False



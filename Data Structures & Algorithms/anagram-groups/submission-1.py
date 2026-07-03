class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for s in strs:
            k = [0] * 26
            for c in s:
                k[ord(c) - ord("a")] += 1

            d[tuple(k)].append(s)

        return [i for i in d.values()]

class Solution:
    # ["a5#b", "hi"]
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "[]"

        conjoined_str = ""
        for s in strs:
            l = len(s)
            conjoined_str += f"{l}#" + s

        return conjoined_str

    # [4#a5#b#1#hi]
    def decode(self, s: str) -> List[str]:
        if s == "[]":
            return []

        lst = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            word = s[j + 1: j + 1 + length]
            lst.append(word)
            
            i = j + 1 + length

        return lst
            

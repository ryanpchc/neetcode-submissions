class Solution:
    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "[]"

        conjoined_str = "5#"
        for s in strs:
            conjoined_str += s + "5#"

        return conjoined_str

    def decode(self, s: str) -> List[str]:
        if s == "[]":
            return []
            
        s = s[2:-2]
        lst = s.split("5#")
        return lst
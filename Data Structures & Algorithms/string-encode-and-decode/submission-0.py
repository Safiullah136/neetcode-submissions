class Solution:

    def encode(self, strs: List[str]) -> str:
        self.boundaries = []
        enc = ""
        for s in strs:
            self.boundaries.append(len(s))
            enc = enc + s

        return enc 

    def decode(self, s: str) -> List[str]:
        dec = []

        curSum = 0
        for b in self.boundaries:
            dec.append(s[curSum:curSum+b])
            curSum += b

        return dec
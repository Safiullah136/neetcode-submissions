class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def df(s):
            if len(s) == 0:
                return True

            if s in memo:
                return memo[s]

            toTry = []
            for i in range(len(s)):
                if s[:i+1] in wordDict:
                    toTry.append(s[i+1:])
                        
            memo[s] = any(df(t) for t in toTry)
            return memo[s]


        return df(s)
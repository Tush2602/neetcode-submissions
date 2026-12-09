class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        def short(s, r):
            if s=="":
                return True
            if r == len(s):
                return False
            if s in memo:
                return memo[s]
            if s[:r+1] in wordDict:
                memo[s[r+1:]] = short(s[r+1:], r=0)
                if memo[s[r+1:]]:
                    return True
            memo[s[:r]] = short(s, r=r+1)
            if memo[s[:r]]:
                return True
            return False
        return short(s, r=0)
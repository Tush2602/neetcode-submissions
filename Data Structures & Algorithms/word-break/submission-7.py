
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        wordSet = set(wordDict)
        n = len(s)

        dp = [False] * (n + 1)
        dp[n] = True

        max_word_len = max(map(len, wordSet))

        for i in range(n - 1, -1, -1):
            for j in range(i + 1, min(n, i + max_word_len) + 1):
                if s[i:j] in wordSet and dp[j]:
                    dp[i] = True
                    break

        return dp[0]

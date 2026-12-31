class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = r = 0
        cnt = {}
        ans = 0

        while r < len(s):
            cnt[s[r]] = cnt.get(s[r],0) + 1
            while (r-l+1) - max(cnt.values())> k:
                cnt[s[l]] -=1
                l+=1
            ans = max(ans, r-l+1)
            r+=1
        return ans



        
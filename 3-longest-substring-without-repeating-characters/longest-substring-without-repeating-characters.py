class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        right=0
        maxi=0
        seen=set()
        while right<len(s):
            if s[right] not in seen:
                seen.add(s[right])
                right+=1
            else:
                maxi=max(maxi,len(seen))
                seen.remove(s[left])
                left+=1
            maxi=max(maxi,len(seen))
        return maxi
        
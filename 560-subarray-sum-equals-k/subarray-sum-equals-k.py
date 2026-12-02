class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq={0:1}
        count=0
        prefix=0
        for i in range(len(nums)):
            prefix+=nums[i]
            req=prefix-k
            count+=freq.get(req,0)
            freq[prefix]=freq.get(prefix,0)+1
        return count



  
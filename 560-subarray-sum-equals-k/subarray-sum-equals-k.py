class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        freq={0:1}
        prefix=0
        count=0
        for i in range(len(nums)):
            prefix += nums[i]
            required=prefix-k
            count+=freq.get(required,0)
            freq[prefix]=freq.get(prefix,0)+1
        return count
        
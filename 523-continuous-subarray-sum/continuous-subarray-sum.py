class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        freq={0:-1}
        prefix=0
        remainder=0
        for i in range(len(nums)):
            prefix+=nums[i]
            remainder=prefix%k
            if remainder in freq:
                a=i-freq[remainder]
                if a>=2:
                    return True
            else:
                freq[remainder]=i
        
       
        return False
       
        
          
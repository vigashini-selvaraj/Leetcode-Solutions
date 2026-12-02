class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        freq={0:-1}
        prefix=0
        rem=0
        maxi=0
        for i in range(len(nums)):
            prefix+=nums[i]
            rem=prefix%k
            if rem in freq:
                maxi=max(maxi,i-freq[rem])
            else:
                freq[rem]=i
        if maxi>=2:
            return True
        return False

       
        
       
       
       
        
          
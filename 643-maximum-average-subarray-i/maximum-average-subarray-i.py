class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        maxi=float(-inf)
        left=0
        a=0
        for right in range(len(nums)-k+1):
            if right==0:
                a+=sum(nums[right:k])                     
            else:
                a-=nums[left]
                a+=nums[left+k]
                left+=1
            b=a/k
            maxi=max(maxi,b)
        return maxi

           


           
   
        
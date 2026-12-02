class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        freq={}
        count=0
        for i in range(len(time)):
            a=time[i]%60
            rem=(60-a)%60
            
            count+=freq.get(rem,0)
            freq[a]=freq.get(a,0)+1
        return count

           
            

        
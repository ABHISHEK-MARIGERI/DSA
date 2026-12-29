class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        n=len(nums)

        if len(nums)==0:
            return 0
        if len(nums)==1:
            return 1    


        my_set=set() 
        for i in range(0,len(nums)):
            my_set.add(nums[i])
        longest=0
        
        for num in my_set:
            if num-1 not in my_set:
                count=0
                x=num
                while x+1 in my_set:
                    count=count+1
                    x=x+1
                longest=max(count,longest)
        return longest+1        


        
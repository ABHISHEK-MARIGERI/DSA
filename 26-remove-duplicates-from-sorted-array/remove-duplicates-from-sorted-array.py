class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        hash_map={}
        n=len(nums)

        for i in range(0,n):
            hash_map[nums[i]]=0

        j=0
        for k in hash_map:
            nums[j]=k
            j=j+1
        return j
        
                
        
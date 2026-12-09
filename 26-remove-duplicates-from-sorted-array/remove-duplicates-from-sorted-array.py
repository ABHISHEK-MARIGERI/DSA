class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:

        i=0
        j=0

        n=len(nums)

        while j<n:
            if nums[i]==nums[j]:
                j=j+1

            else:
                i=i+1
                nums[i]=nums[j]
                j=j+1

        return i+1           

                
        
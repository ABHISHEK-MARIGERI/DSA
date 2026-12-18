class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        even,odd=0,1
        result=[0]*n

        for i in range(n):
            if nums[i]>=0:
                result[even]=nums[i]
                even+=2
            else:
                result[odd]=nums[i]
                odd+=2

        return result            
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        even=[] #3,1,2
        odd=[]#-2,-5,-4

        for i in range(len(nums)):
            if nums[i]>0:
                even.append(nums[i])
            else:
                odd.append(nums[i])    
        
        for i in range(0,len(even)):
            nums[i*2]=even[i]
            nums[(i*2)+1]=odd[i]

        return nums    
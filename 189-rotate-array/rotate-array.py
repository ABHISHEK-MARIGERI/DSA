class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        n=len(nums)
        if n==1:
            return
        k=k%n     
        def rotate(nums,left,right):
            while left<=right:
                nums[left],nums[right]=nums[right],nums[left]
                left=left+1
                right=right-1
           
        rotate(nums,0,n-k-1)
        rotate(nums,n-k,n-1)
        rotate(nums,0,n-1)        




        
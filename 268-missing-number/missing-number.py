class Solution:
    def missingNumber(self, nums: List[int]) -> int:
       hash_map={}
       n=len(nums)

       for i in range(0,n+1):
        hash_map[i]=0

       for i in nums:
        hash_map[i]=1

       for i in hash_map:
        if hash_map[i]<1:
          return i
    












             
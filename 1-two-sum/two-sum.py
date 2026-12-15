class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map={}
        n=len(nums)
        for i in range(0,n):
            hash_map[nums[i]]=i

        for i in range(0,n):
            remaining=target-nums[i]

            if remaining in hash_map and hash_map[remaining] != i:
                return [i,hash_map[remaining]]    


           

     
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       hashmap = {}

       for i, n in enumerate(nums):
        req_n = target - n
        if req_n in hashmap:
            return [hashmap[req_n],i]
        
        hashmap[n]=i
            
    
        


            
        
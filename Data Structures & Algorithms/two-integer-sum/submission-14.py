class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i, n in enumerate(nums):
            req_num = target-n

            if req_num in hashmap:
                return [hashmap[req_num],i]
            hashmap[n]=i
            
        return []

            
            
    
        


            
        
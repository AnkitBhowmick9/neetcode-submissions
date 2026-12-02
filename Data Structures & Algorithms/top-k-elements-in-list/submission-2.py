from collections import defaultdict 
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_count = defaultdict(list)

        for i in range(len(nums)):
            num_count[nums[i]].append(i)
        
        result = []
        while k > 0:
            first = 0
            num_len = 0
            for key,value in num_count.items():
                if len(value) > num_len and key not in result:
                    first = key
                    num_len = len(value)
            result.append(first)
            k -= 1
        return result

from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = {}

        # Step 1: Count frequency of each number
        for n in nums:
            res[n] = res.get(n, 0) + 1

        # Step 2: Sort numbers by frequency (highest first)
        sorted_nums = sorted(res, key=res.get, reverse=True)

        # Step 3: Return the top k frequent numbers
        return sorted_nums[:k]

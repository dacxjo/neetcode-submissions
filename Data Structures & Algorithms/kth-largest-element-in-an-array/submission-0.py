import heapq


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        
        neg_nums = [-x for x in nums]

        heapq.heapify(neg_nums)

        result = 0

        for _ in range(k):
            result = -heapq.heappop(neg_nums)

        return result
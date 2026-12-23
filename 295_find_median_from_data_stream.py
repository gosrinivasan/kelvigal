"""LeetCode 295 - Find Median from Data Stream

https://leetcode.com/problems/find-median-from-data-stream/

Design a class that receives integers one at a time and can report the
median of all integers received so far.

For an odd count, return the middle value in sorted order.
For an even count, return the average of the two middle values.

Example
    addNum(5)
    addNum(2)
    findMedian()  # 3.5
    addNum(8)
    findMedian()  # 5.0
    addNum(1)
    findMedian()  # 3.5

Constraints
    - -100000 <= num <= 100000
    - At most 50000 calls to addNum and findMedian combined.
    - findMedian is called only after at least one number has been added.
"""


class MedianFinder:
    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        pass

    def addNum(self, num: int) -> None:
        pass

    def findMedian(self) -> float:
        if len(min_heap) == len(max_heap):
            return (min_heap[0] + max_heap[0])/2
        else:
            return max_heap[0]


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()

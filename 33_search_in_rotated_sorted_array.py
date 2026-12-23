"""LeetCode 33 - Search in Rotated Sorted Array

https://leetcode.com/problems/search-in-rotated-sorted-array/

An array of distinct integers was originally sorted in ascending order.
It may have been rotated at an unknown index.

Given this array and a target integer, return the index of the target
in the rotated array, or -1 if the target is absent.

Required time complexity: O(log n).

Examples
    nums = [4, 5, 6, 7, 0, 1, 2], target = 0 -> 4
    nums = [4, 5, 6, 7, 0, 1, 2], target = 3 -> -1
    nums = [1], target = 0 -> -1
    nums = [1, 3, 5], target = 3 -> 1
    nums = [3, 1], target = 1 -> 1

Constraints
    - 1 <= len(nums) <= 5000
    - nums contains distinct integers.
    - -10000 <= nums[i], target <= 10000
"""

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        pass

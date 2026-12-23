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
        def find_pivot(nums):

            l, r = 0, len(nums)-1
            target = -1
            #vanilla binary search
            mid = (l+r)/2
            while l<=r:
                if target == nums[mid]:
                    return mid
                elif target > nums[mid]:
                    left = mid + 1
                else:
                    right = mid - 1
            return -1

            #modify vanilla binary search to find pivot
            l, r = 0, len(nums)-1
            #everywhere else nums[i-1] < nums[i]
            #only in pivot
            #nums[i-1]>nums[i], return i
            mid = (l+r)/2
            if nums[0] < nums[-1]:
                return 0 #array is sorted 
            while l<=r:
                if mid-1 >=0 and nums[mid]>nums[mid-1]:
                    return mid


                #target here -> nums[i-1]>nums[i]
                #cond:
                if nums[mid]>nums[-1]:
                    left = mid + 1
                else:
                    right = mid - 1






            


        pass

class binarySearch():
    def __init__(self, nums):
        self.nums = nums
    
    def find_element(self, target) -> int:
        
        nums = self.nums
        l, r = 0, len(nums) - 1
        mid = (l+r)/2
        while l <= r:
            if target == nums[mid]:
                return mid
            elif target < nums[mid]:
                r = mid - 1
            else:
                l = mid + 1
        return -1

    



if __name__ == '__main__':
    
    b
